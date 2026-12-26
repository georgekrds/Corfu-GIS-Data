"""Turn a map export into a dataset with the field names of its folder.

Usage: python scripts/convert.py export.kml data/trails/my_new_paths.geojson
The folder (trails, water, parks, ...) decides the layer type.
"""

import sys
from collections import Counter
from pathlib import Path
from typing import Any

import geo
from schema import KINDS

Props = dict[str, Any]

# 1. ΣΤΗΛΕΣ
# 1.1 ΣΥΝΩΝΥΜΑ
COLUMNS = {
    "NAME GREEK": "NAME",
    "GREEK NAME": "NAME",
    "NAME (GREEK)": "NAME",
    "ST_NAME": "NAME",
    "ST_NAME_GREEK(EL)": "NAME",
    "STN_NAME": "NAME",
    "NAME ENGLISH": "NAME_EN",
    "ENGLISH NAME": "NAME_EN",
    "ENLGISH NAME": "NAME_EN",
    "NAME (ENGLISH)": "NAME_EN",
    "ST_NAME_ENGLISH": "NAME_EN",
    "ST_NAME_ENGLISH(EN)": "NAME_EN",
    "STN_NAME_ENLGISH": "NAME_EN",
    "ALT_NAME GREEK": "ALT_NAME",
    "ALTERNATIVE NAME GREEK": "ALT_NAME",
    "ST_NM_A1": "ALT_NAME",
    "ALT_NAME ENGLISH": "ALT_NAME_EN",
    "ALTERNATIVE NAME ENGLISH": "ALT_NAME_EN",
    "PEDEST": "TYPE",
    "PEDEST ROAD TYPE": "TYPE",
    "ROAD TYPE": "TYPE",
    "ROAD_TYPE": "TYPE",
    "BUILDING TYPE": "TYPE",
    "BUILDING_TYPE": "TYPE",
    "ELEVATION": "ELEV",
    "ADRESS": "ADDRESS",
    "PHONE_NUM": "PHONE",
    "ROAD NUMBER": "RT_NUMBER",
    "ROAD_ NUMBER": "RT_NUMBER",
    "HIGHWAY NUMBER": "RT_NUMBER",
}

# 1.2 ΟΝΟΜΑΤΑ
NAME_FIELDS = {
    "bicycle": ("ST_NAME", "ST_NAME_EN"),
    "boundaries": ("NAME_EL", "NAME_EN"),
    "roads": ("ST_NAME", "ST_NAME_EN"),
    "trails": ("ST_NAME", "ST_NAME_EN"),
    "transit": ("STN_NAME", "STN_NAME_E"),
    "closures": ("ROAD_NAME", "ROAD_NAME_EN"),
}

# 2. ΔΡΟΜΟΙ
# 2.1 ΤΥΠΟΙ
WALK = {
    "ROAD_TYPE": "Pedestrian path",
    "PED_FAC": "WALKING_PATH",
    "CAR_RESTR": "DISALLOWED",
}
TRAIL = {"ROAD_TYPE": "Trail", "PED_FAC": "TRAIL", "CAR_RESTR": "DISALLOWED"}
SIDEWALK = {
    "ROAD_TYPE": "Sidewalk",
    "PED_FAC": "SIDEWALK",
    "CAR_RESTR": "DISALLOWED",
}
ROAD_TYPES = {
    "walkway": WALK,
    "pedestrian road": WALK,
    "pedestrian street": WALK,
    "path": TRAIL,
    "trail": TRAIL,
    "sidewalk": SIDEWALK,
    "parking lane": {"USAGE": "Parking"},
    "oneway road": {"DIR": "FORWARD"},
    "road tunnel": {"ELEV": "TUNNEL"},
    "walkway tunnel": WALK | {"ELEV": "TUNNEL"},
    "gravel road": {"SURFACE": "UNPAVED"},
    "remove": {"REMOVAL": "Geometry not existing"},
    "limited access road": {"PRIVATE_RESTR": "RESTRICTED ACCESS"},
    "under construction": {
        "UNDER_CONST": "CONSTRUCTION_STARTED",
        "CON_START_TIME": "unknown",
        "CON_END_TIME": "unknown",
    },
}
LEVELS = ("bridge", "stairs", "steps", "tunnel")

# 2.2 ΕΤΙΚΕΤΕΣ
HIGHWAYS = {
    "footway": "walkway",
    "pedestrian": "walkway",
    "steps": "walkway",
    "cycleway": "walkway",
    "path": "trail",
    "track": "trail",
}
PAVED = {
    "asphalt",
    "chipseal",
    "cobblestone",
    "concrete",
    "metal",
    "paved",
    "paving_stones",
    "sett",
    "wood",
}
UNPAVED = {
    "compacted",
    "dirt",
    "earth",
    "fine_gravel",
    "grass",
    "gravel",
    "ground",
    "mud",
    "pebblestone",
    "rock",
    "sand",
    "unpaved",
}
ONEWAY = {"yes": "FORWARD", "-1": "REVERSE", "no": "BI-DIRECTIONAL"}

# 3. ΥΠΟΛΟΙΠΑ
# 3.1 ΠΟΔΗΛΑΤΑ
BIKES = {
    "bike friendly pedestrian path": "ROADSIDE BIKE FRIENDLY PEDESTRIAN PATH",
    "bike lane with pedestrian path": "ROADSIDE BIKE FRIENDLY PEDESTRIAN PATH",
}

# 3.2 ΕΤΙΚΕΤΕΣ
TYPE_TAGS = {
    "water": ("water", "waterway", "leisure", "natural", "amenity", "landuse"),
    "parks": ("leisure", "landuse", "natural", "amenity", "place", "historic"),
    "poi": ("tourism", "historic", "amenity", "leisure", "shop", "natural"),
    "boundaries": ("place", "boundary"),
}
TAG_KEYS = {"@id", "building", "highway", "landuse", "leisure", "natural", "waterway"}
PERSONAL_TAGS = ("phone", "email", "contact:phone", "contact:email")


# 4. ΑΝΑΛΥΣΗ
# 4.1 ΔΙΑΧΩΡΙΣΜΟΣ
def split_columns(raw: Props) -> tuple[Props, Props]:
    mine: Props = {}
    tags: Props = {}
    tagged = not TAG_KEYS.isdisjoint(raw)
    for key, value in raw.items():
        if tagged and key == key.lower():
            tags[key.removeprefix("@")] = value
            continue
        upper = " ".join(key.upper().split())
        name = COLUMNS.get(
            upper, key if key == key.lower() else upper.replace(" ", "_")
        )
        if name in mine and mine[name] != value:
            name = upper.replace(" ", "_")
        mine[name] = value
    if not tagged:
        title = mine.pop("name", "")
        note = mine.pop("description", "")
        if title:
            mine.setdefault("TYPE" if title.lower() in ROAD_TYPES else "NAME", title)
        if note.lower() in LEVELS:
            mine.setdefault("ELEV", note)
        elif note and "NAME GREEK:" not in note:
            mine["DESCRIPTION"] = note
    return mine, tags


# 4.2 ΔΡΟΜΟΙ
def road_fields(mine: Props, tags: Props) -> Props:
    out: Props = {}
    highway = tags.get("highway", "")
    kind = str(mine.pop("TYPE", "")) or HIGHWAYS.get(highway, "")
    if tags.get("footway") == "sidewalk" and kind.lower() in ("", "walkway"):
        kind = "sidewalk"
    if kind.lower() in ROAD_TYPES:
        out |= ROAD_TYPES[kind.lower()]
    elif kind:
        out["ROAD_CLASS"] = kind.capitalize()

    level = str(mine.pop("ELEV", "")).lower()
    if "tunnel" in level or tags.get("tunnel", "no") != "no":
        out["ELEV"] = "TUNNEL"
    elif "bridge" in level or tags.get("bridge", "no") != "no":
        out["ELEV"] = "BRIDGE"
    if "stair" in level or "step" in level or highway == "steps":
        out["USAGE"] = "Stairs"
    if tags.get("service") == "parking_aisle":
        out["USAGE"] = "Parking"
    if tags.get("junction") == "roundabout":
        out["USAGE"] = "Roundabout"

    surface = tags.get("surface", "").split(":")[0]
    if surface in PAVED or surface in UNPAVED:
        out.setdefault("SURFACE", "PAVED" if surface in PAVED else "UNPAVED")
    if (oneway := mine.pop("ONEWAY", tags.get("oneway"))) in ONEWAY:
        out["DIR"] = ONEWAY[oneway]
    if tags.get("maxspeed", "").isdigit():
        out["SPEED_LM"] = f"{tags['maxspeed']} km/h"
    if car := mine.pop("CAR", None):
        out["CAR_RESTR"] = car.upper()
    elif tags.get("motor_vehicle") == "no":
        out["CAR_RESTR"] = "DISALLOWED"
    if tags.get("bicycle") == "no":
        out["BIKE_RESTR"] = "DISALLOWED"
    if mine.pop("RESTRICTED", "no") == "yes" or tags.get("access") == "customers":
        out["PRIVATE_RESTR"] = "RESTRICTED ACCESS"
    elif tags.get("access") == "private":
        out["PRIVATE_RESTR"] = "PRIVATE"
    if number := mine.pop("RT_NUMBER", tags.get("ref")):
        out["RT_Name"] = str(number).removesuffix(".0")
    if other := mine.pop("ALT_NAME", tags.get("alt_name")):
        out["ST_NM_A1"] = other
    return out


# 4.3 ΠΟΔΗΛΑΤΑ
def bike_fields(mine: Props, tags: Props) -> Props:
    out = road_fields(mine, tags)
    facility = BIKES.get(str(mine.pop("BIKE", "")).lower(), "BIKE TRAIL")
    out |= {"BIKE_FACILITY_CATEGORY": "BIKE TRAIL", "BIKE_FACILITY_TYPE": facility}
    out["BIKE_DIR"] = out.pop("DIR", "BI-DIRECTIONAL")
    for name in ("ROAD_TYPE", "PED_FAC"):
        out.pop(name, None)
    return out


# 4.4 ΚΤΙΡΙΑ
def building_fields(mine: Props, tags: Props) -> Props:
    out: Props = {"TYPE": "Building"}
    category = mine.pop("TYPE", None) or next(
        (
            tags[key]
            for key in ("amenity", "tourism", "building")
            if tags.get(key, "yes") != "yes"
        ),
        None,
    )
    if category:
        out["CATEG"] = str(category).replace("_", " ").capitalize()
    if address := mine.pop("ADDRESS", None):
        out["FULL_AD"] = address
    for name, key in (
        ("ST_NAME", "addr:street"),
        ("ST_NUM", "addr:housenumber"),
        ("LOCALITY", "addr:city"),
        ("POSTAL", "addr:postcode"),
    ):
        if key in tags:
            out[name] = tags[key]
    return out


# 4.5 ΣΤΑΘΜΕΥΣΗ
def parking_fields(mine: Props, tags: Props) -> Props:
    mine.pop("TYPE", None)
    garage = tags.get("parking") in ("multi-storey", "underground")
    out: Props = {"TYPE": "Garage" if garage else "Lot"}
    if tags.get("fee") in ("yes", "no"):
        price = "paid" if tags["fee"] == "yes" else "free"
        out["ATTR"] = f"has_parking_{'garage' if garage else 'lot'}_{price}"
    return out


# 4.6 ΓΕΝΙΚΑ
def plain_fields(kind: str, mine: Props, tags: Props) -> Props:
    value = mine.pop("TYPE", None) or next(
        (
            tags[key]
            for key in TYPE_TAGS.get(kind, ())
            if tags.get(key, "yes") not in ("yes", "water")
        ),
        None,
    )
    out: Props = {"TYPE": str(value).replace("_", " ").capitalize()} if value else {}
    if address := mine.pop("ADDRESS", None):
        out["FULL_AD"] = address
    for name in ("phone", "website"):
        if kind == "poi" and name in tags:
            out[name.upper()] = tags[name]
    return out


# 5. ΜΕΤΑΤΡΟΠΗ
# 5.1 ΠΕΔΙΑ
def to_fields(kind: str, raw: Props) -> Props:
    mine, tags = split_columns(raw)
    name = mine.pop("NAME", None) or tags.get("name:el") or tags.get("name")
    name_en = mine.pop("NAME_EN", None) or tags.get("name:en") or tags.get("int_name")
    if kind in ("roads", "trails"):
        out = road_fields(mine, tags)
    elif kind == "bicycle":
        out = bike_fields(mine, tags)
    elif kind == "buildings":
        out = building_fields(mine, tags)
    elif kind == "parking":
        out = parking_fields(mine, tags)
    else:
        out = plain_fields(kind, mine, tags)
    field, field_en = NAME_FIELDS.get(kind, ("NAME", "NAME_EN"))
    out |= {field: name, field_en: name_en}

    known = KINDS[kind].fields
    ordered = {key: out[key] for key in known if out.get(key)}
    ordered |= {key: value for key, value in out.items() if value}
    ordered |= {key: value for key, value in mine.items() if key not in ordered}
    if tags:
        hidden = PERSONAL_TAGS if kind not in ("poi", "buildings") else ()
        ordered["tags"] = {key: tags[key] for key in tags if key not in hidden}
    return ordered


# 5.2 ΣΤΟΙΧΕΙΑ
def convert(
    kind: str, dataset: str, features: list[geo.Feature]
) -> tuple[list[geo.Feature], Counter[str]]:
    kept: list[geo.Feature] = []
    skipped: Counter[str] = Counter()
    seen: dict[str, Props] = {}
    for geom, raw in features:
        shapes = KINDS[kind].shapes
        skipped.update(
            part.geom_type for part in geo.parts(geom) if part.geom_type not in shapes
        )
        props = to_fields(kind, raw)
        for piece in map(geo.settled, geo.by_shape(geom, shapes)):
            code = geo.stable_id(dataset, piece)
            while code in seen and seen[code] != props:
                code = geo.stable_id(code, piece)
            if code in seen:
                skipped["duplicate"] += 1
                continue
            seen[code] = props
            kept.append((piece, {"ID": code} | props))
    return kept, skipped


# 6. ΕΚΤΕΛΕΣΗ
def main() -> None:
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    source, target = Path(sys.argv[1]), Path(sys.argv[2])
    kind = target.parent.name
    if kind not in KINDS:
        sys.exit(f"The folder must be one of: {', '.join(KINDS)}")
    kept, skipped = convert(kind, target.stem, geo.read(source))
    written = geo.write_layer(target.with_suffix(""), kept)
    print(f"{written}: {len(kept)} features, skipped {dict(skipped)}")
    print("Now add a row for it in data/catalog.csv")


if __name__ == "__main__":
    main()
