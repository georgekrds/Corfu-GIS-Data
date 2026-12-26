"""Download the open data of the municipality and of the ministries into data/.

Usage: python scripts/fetch.py [layer ...]
Without a layer it downloads all of them. LAYERS holds their names,
for example municipal/fire_hydrants. A feature keeps its ID when it is still there.
"""

import io
import json
import re
import sys
import zipfile
import zlib
from collections import Counter
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from functools import partial
from http.client import HTTPException
from pathlib import Path
from typing import Any
from urllib.parse import urlencode
from urllib.request import Request, urlopen

import geo
from catalog import ROOT
from schema import KINDS, OWNER, PRIVATE_FIELDS
from shapely.errors import ShapelyError
from shapely.geometry import Point, shape

Props = dict[str, Any]

# 1. ΡΥΘΜΙΣΕΙΣ
SERVER = "https://services.opendatacorfu.gr/geoserver/corfu/wfs"
CHARGERS = (
    "https://electrokinisi.yme.gov.gr/public/static_files/"
    "GR.IDRO.static.data.latest.json.zip"
)
WORKERS = 4
TIMEOUT = 300
FAILURES = (
    OSError,
    ValueError,
    LookupError,
    TypeError,
    AttributeError,
    HTTPException,
    zipfile.BadZipFile,
    zlib.error,
    ShapelyError,
)

# 2. ΚΑΘΑΡΙΣΜΟΣ
# 2.1 ΠΕΡΙΤΤΑ
UNUSED = ("gid", "fid", "cid", "id", "ogc_fid", "landtype_d", "kathgordx_")
UNUSED_STARTS = ("objectid", "shape_", "orig_fid", "distance", "these", "egsa87")


# 2.2 ΤΙΜΕΣ
def value_of(value: Any) -> Any:
    if isinstance(value, float):
        value = round(value, 2) if abs(value) >= 1000 else float(f"{value:.6g}")
        return int(value) if value.is_integer() else value
    return OWNER.sub("", value).strip() if isinstance(value, str) else value


def tidy(raw: Props, **fixed: str) -> Props:
    result = {
        key: value_of(value)
        for key, value in raw.items()
        if key.lower() not in UNUSED
        and not key.lower().startswith(UNUSED_STARTS)
        and key not in PRIVATE_FIELDS
    }
    return fixed | {
        key: value for key, value in result.items() if value not in (None, "")
    }


# 3. ΠΕΔΙΑ
# 3.1 ΣΧΟΛΕΙΑ
SCHOOLS = {
    "Νηπιαγωγείο": "Kindergarten",
    "Δημοτικό": "Primary school",
    "Γυμνάσιο": "Middle school",
    "Λύκειο": "High school",
    "Τεχν. Λύκειο": "Technical high school",
    "Μετα-Βθμια": "Post-secondary school",
    "Γραφείο": "Education office",
    "Περιφ. Δ/νση": "Education office",
}


def school(raw: Props) -> Props:
    codes = {key: raw[key] for key in ("RecId", "Class", "ClassId", "DimenotId")}
    return {
        "NAME": raw["Name"],
        "TYPE": SCHOOLS[raw["Class"]],
        **{key: str(value) for key, value in codes.items() if value is not None},
    }


# 3.2 ΒΡΕΦΟΝΗΠΙΑΚΟΙ
def nursery(raw: Props) -> Props:
    return {
        "NAME": raw["onomasia"],
        "TYPE": "Nursery school",
        "FULL_AD": raw["Address"],
        "PHONE": raw["Phone"],
        "RecID": str(raw["RecID"]),
        "Places": str(raw["Places"] or ""),
    }


# 3.3 ΔΙΕΥΘΥΝΣΕΙΣ
def address(raw: Props) -> Props | None:
    if not raw["geodatanumber"]:
        return None
    return {
        "ST_NUM": str(raw["geodatanumber"]),
        "ST_NAME": raw["geodataname1"],
        "LOCALITY": re.sub(r"\s*\(.*\)", "", raw["areaoikismosname"]),
        "POSTAL": raw["geodatazipcode"],
        "SOURCE_ID": str(raw["geodataid"]),
    }


# 3.4 ΓΕΩΤΕΜΑΧΙΑ
def parcel(raw: Props) -> Props:
    return {"APN": raw["kaek"], "TYPE": "Parcel", "AREA_M2": round(raw["area"], 1)}


# 3.5 ΤΑΧΥΔΡΟΜΙΚΟΙ
def postal(raw: Props) -> Props:
    code = raw["zipchar"]
    return {"NAME_EN": code, "NAME_EL": code, "TYPE": "Postal code"}


# 3.6 ΚΡΟΥΝΟΙ
def hydrant(raw: Props) -> Props:
    unit = raw["dimotiki_enothta"].removeprefix("ΔΗΜΟΤΙΚΗ ΕΝΟΤΗΤΑ ").strip()
    return {"TYPE": "Fire hydrant", "SERIAL": raw["serial"], "MUNICIPAL_UNIT": unit}


# 3.7 NATURA
NATURA = {
    "GR2230001": ("Λιμνοθάλασσα Αντινιώτη", "Antinioti Lagoon"),
    "GR2230002": ("Λιμνοθάλασσα Κορισσίων", "Korission Lagoon"),
    "GR2230003": ("Αλυκή Λευκίμμης", "Lefkimmi Salt Pans"),
    "GR2230005": (
        "Παράκτια θαλάσσια ζώνη από Κανόνι έως Μεσογγή",
        "Coastal sea zone from Kanoni to Mesongi",
    ),
    "GR2230007": (
        "Λιμνοθάλασσα Κορισσίων και νήσος Λαγούδια",
        "Korission Lagoon and Lagoudia islet",
    ),
    "GR2230008": (
        "Διαπόντια νησιά (Οθωνοί, Ερείκουσα, Μαθράκι και βραχονησίδες)",
        "Diapontia Islands (Othonoi, Ereikousa, Mathraki, and islets)",
    ),
    "GR2230009": (
        "Λιμνοθάλασσα Αντινιώτη και ποταμός Φόνισσας",
        "Antinioti Lagoon and Fonissas River",
    ),
    "GR2230010": (
        "Θαλάσσια περιοχή Διαπόντιων νήσων",
        "Sea area of the Diapontia Islands",
    ),
}


def natura(raw: Props) -> Props | None:
    code = raw["sitecode"]
    if code not in NATURA:
        return None
    name, english = NATURA[code]
    return {
        "TYPE": "Natura 2000 site",
        "NAME": name,
        "NAME_EN": english,
        "Sitecode": code,
        "Designation": raw["type_gr"],
    }


# 4. ΕΠΙΠΕΔΑ
@dataclass(frozen=True)
class Source:
    """One layer: the names on the server and the function that makes its fields."""

    tables: dict[str, Callable[[Props], Props | None]]
    key: str = ""
    decimals: int = geo.DECIMALS
    where: str = ""


def typed(name: str) -> Callable[[Props], Props]:
    return partial(tidy, TYPE=name)


EMISSIONS = "env_pol_ekpompes_apo_"
LAYERS = {
    "addresses/house_numbers": Source({"stat_arithmoi_odwn": address}, "SOURCE_ID"),
    "boundaries/postal_codes": Source({"stat_taxydromikoi_kodikes": postal}),
    "parcels/land_parcels": Source({"cad_pol_leitourgoun": parcel}, "APN", 6),
    "parks/natura_2000_sites": Source(
        {"natura_v30": natura}, "Sitecode", where="sitecode LIKE 'GR223%'"
    ),
    "poi/schools": Source({"EDUCATION_POINTS": school}, "ClassId"),
    "poi/nurseries": Source({"PAIDIKOI_STATHMOI": nursery}, "RecID"),
    "municipal/fire_hydrants": Source(
        {"v_cprot_theseis_pyrosvestikon_krounon_final": hydrant}, "SERIAL"
    ),
    "municipal/geological_map": Source({"geo_pol_geologikos_xartis": tidy}),
    "municipal/geological_faults": Source(
        {"geo_lin_geologika_rigmata": tidy, "geo_pol_tectonic": tidy}
    ),
    "municipal/forest_map_ratified": Source({"dkx_pol_kyrosh": tidy}, decimals=6),
    "municipal/forest_map_amendment_2022": Source(
        {"dxk_pol_dasikos_chartis_anartisi_2022": tidy}, decimals=6
    ),
    "municipal/monument_areas": Source({"clt_pol_mnimeia": typed("Monument")}),
    "municipal/protected_places": Source(
        {
            "clt_pol_archaiologikoi_choroi": typed("Archaeological site"),
            "clt_poi_archaiologikoi_choroi": typed("Archaeological site"),
            "clt_pol_istorikoi_topoi": typed("Historic place"),
            "clt_poi_istorikoi_topoi": typed("Historic place"),
            "clt_pol_topia_fysikoy_kalloys": typed("Landscape of natural beauty"),
            "clt_pol_zones_prostasias": typed("Protection zone"),
        }
    ),
    "municipal/air_emissions": Source(
        {
            EMISSIONS + "aerodromia": typed("Airport"),
            EMISSIONS + "georgikes_drastiriotites_chrisi_lipasmaton": typed(
                "Farming: fertilisers"
            ),
            EMISSIONS + "georgikes_drastiriotites_kafsi_viomaza": typed(
                "Farming: burning of biomass"
            ),
            EMISSIONS + "kentriki_thermansi": typed("Central heating"),
            EMISSIONS + "odikes_metafores": typed("Road transport"),
            EMISSIONS + "pratiria_kafsimon": typed("Petrol stations"),
            EMISSIONS + "viomichania": typed("Industry"),
        }
    ),
    "municipal/city_blocks_2021": Source({"stat_perigramma_tetragonon_2021": tidy}),
    "municipal/population_2011": Source({"stat_plithismos_ana_koinotita_2011": tidy}),
    "municipal/optical_fibre_routes": Source({"MANWELLS": tidy}),
    "municipal/slate_quarries": Source({"qua_pol_latomeia_sxistolithikon": tidy}),
}


# 5. ΛΗΨΗ
def download(url: str) -> bytes:
    request = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(request, timeout=TIMEOUT) as reply:
        return reply.read()


# 5.1 ΔΗΜΟΣ
def table(name: str, where: str) -> list[dict[str, Any]]:
    query = {
        "service": "WFS",
        "version": "2.0.0",
        "request": "GetFeature",
        "typeNames": f"corfu:{name}",
        "srsName": "EPSG:4326",
        "outputFormat": "application/json",
    }
    if where:
        query["cql_filter"] = where
    found = json.loads(download(f"{SERVER}?{urlencode(query)}"))["features"]
    if not found:
        raise ValueError(f"the server sent no shapes for {name}")
    return found


def municipal(name: str) -> Iterator[geo.Feature]:
    source = LAYERS[name]
    shapes = KINDS[name.split("/")[0]].shapes
    for remote, fields in source.tables.items():
        for item in table(remote, source.where):
            props = fields(item["properties"])
            if not props or not item["geometry"]:
                continue
            for geom in geo.by_shape(shape(item["geometry"]), shapes):
                try:
                    yield geo.settled(geom, source.decimals), props
                except IndexError:
                    print(f"{name}: skipped a shape without area")


# 5.2 ΦΟΡΤΙΣΤΕΣ
PLUGS = {
    "IEC_62196_T2": "Type 2",
    "IEC_62196_T2_COMBO": "CCS2",
    "CHADEMO": "CHAdeMO",
    "DOMESTIC_F": "Schuko",
}


def on_corfu(x: float, y: float) -> bool:
    """Corfu, its small islands, and Paxoi, without the mainland across the strait."""
    return 19.3 < x < 20.3 and 39.1 < y < 39.9 and (x < 20.13 or y < 39.27)


def chargers() -> Iterator[geo.Feature]:
    with zipfile.ZipFile(io.BytesIO(download(CHARGERS))) as archive:
        text = archive.read(archive.namelist()[0]).decode("utf-8-sig")
    for item in json.loads(text)["Locations"]:
        spot = item["coordinates"]
        x, y = float(spot["longitude"]), float(spot["latitude"])
        if not item.get("publish") or not on_corfu(x, y):
            continue
        points = item.get("evses") or []
        plugs = [plug for point in points for plug in point.get("connectors") or []]
        kinds = Counter(PLUGS.get(plug["standard"], plug["standard"]) for plug in plugs)
        power = max((plug.get("max_electric_power") or 0 for plug in plugs), default=0)
        always = (item.get("opening_times") or {}).get("twentyfourseven")
        code = re.sub(r"\s", "", item.get("postal_code") or "")
        props = {
            "NAME": " ".join((item.get("name") or item["id"]).split()),
            "TYPE": "EV charging station",
            "OPERATOR": (item.get("operator") or {}).get("name", ""),
            "FULL_AD": " ".join((item.get("address") or "").split()),
            "POSTAL": code
            if re.fullmatch(r"49\d{3}", code) and code != "49100"
            else "",
            "POINTS": len(points),
            "CONNECTORS": ", ".join(f"{n} x {kind}" for kind, n in kinds.items()),
            "MAX_KW": value_of(power / 1000) or "",
            "OPEN_24_7": {True: "yes", False: "no"}.get(always, ""),
            "STATION_ID": item["id"],
        }
        yield Point(x, y), {key: value for key, value in props.items() if value != ""}


# 6. ΕΓΓΡΑΦΗ
# 6.1 ΤΑΥΤΟΤΗΤΕΣ
def with_ids(
    name: str, key: str, data: list[geo.Feature], old: list[geo.Feature]
) -> list[geo.Feature]:
    known = {str(props.get(key)): props["ID"] for _, props in old}
    uses = Counter(str(props.get(key)) for _, props in data)
    uses |= Counter(str(props.get(key)) for _, props in old)
    result: list[geo.Feature] = []
    seen: set[str] = set()
    for geom, props in data:
        mark = str(props[key]) if key else json.dumps(props, ensure_ascii=False)
        code = geo.stable_id(name + mark, geom)
        if key and uses[mark] == 1:
            code = known.get(mark, code)
        if code not in seen:
            seen.add(code)
            result.append((geom, {"ID": code} | props))
    return result


# 6.2 ΑΠΟΘΗΚΕΥΣΗ
def existing(base: Path) -> list[geo.Feature]:
    single = base.with_name(base.name + ".geojson")
    path = base if base.is_dir() else single
    return geo.read(path) if path.exists() else []


def save(name: str) -> str:
    base = ROOT / "data" / name
    if name == CHARGING:
        key, data = "STATION_ID", list(chargers())
    else:
        key, data = LAYERS[name].key, list(municipal(name))
    if not data:
        raise ValueError("the server sent no shapes")
    data = with_ids(name, key, data, existing(base) if key else [])
    written = geo.write_layer(base, data)
    parts = len(geo.layer_files(written))
    return f"{written.relative_to(ROOT).as_posix()}: {len(data)} shapes, {parts} files"


def attempt(name: str) -> tuple[bool, str]:
    try:
        return True, save(name)
    except FAILURES as error:
        return False, f"{name}: FAILED, {error!r}"


# 7. ΕΚΤΕΛΕΣΗ
CHARGING = "charging/public_chargers"


def main() -> None:
    every = [*LAYERS, CHARGING]
    names = sys.argv[1:] or every
    if unknown := set(names) - set(every):
        sys.exit(f"unknown layers: {', '.join(sorted(unknown))}")
    good = True
    with ThreadPoolExecutor(WORKERS) as pool:
        for done, text in pool.map(attempt, names):
            print(text, flush=True)
            good = good and done
    sys.exit(not good)


if __name__ == "__main__":
    main()
