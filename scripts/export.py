"""Build the packages to upload to Google Maps Content Partners.

Usage: python scripts/export.py
Every dataset of data/catalog.csv becomes a Shapefile ZIP and a KML file.
"""

import io
import json
import shutil
import zipfile
from collections import Counter
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape, quoteattr

import geo
import shapefile
from catalog import ROOT, Entry, load
from schema import DBF_NAMES, KINDS
from shapely import get_coordinates, orient_polygons
from shapely.geometry import LineString
from shapely.geometry.base import BaseGeometry

# 1. ΡΥΘΜΙΣΕΙΣ
OUTPUT = ROOT / "google_ready"
FOLDERS = {"yes": "upload", "check rights": "check_rights_first"}
WGS84 = (
    'GEOGCS["GCS_WGS_1984",DATUM["D_WGS_1984",'
    'SPHEROID["WGS_1984",6378137.0,298.257223563]],'
    'PRIMEM["Greenwich",0.0],UNIT["Degree",0.0174532925199433]]'
)
SHAPE_TYPES = {
    "Point": shapefile.POINT,
    "LineString": shapefile.POLYLINE,
    "Polygon": shapefile.POLYGON,
}
MAX_TEXT = 254
REGION = {"ADMIN": "Ionian Islands", "CNTRY": "GR"}
FIXED_DATE = (2020, 1, 1, 0, 0, 0)

Row = dict[str, str]


# 2. ΠΡΟΕΤΟΙΜΑΣΙΑ
# 2.1 ΔΙΑΣΤΑΥΡΩΣΕΙΣ
def split_at_junctions(features: list[geo.Feature]) -> list[geo.Feature]:
    lines = [(part, props) for geom, props in features for part in geo.parts(geom)]
    uses: Counter[tuple[float, float]] = Counter()
    for line, _ in lines:
        uses.update({(x, y) for x, y in get_coordinates(line)})
    result: list[geo.Feature] = []
    for line, props in lines:
        points = [(x, y) for x, y in get_coordinates(line)]
        pieces, start = [], 0
        for index in range(1, len(points)):
            if index == len(points) - 1 or uses[points[index]] > 1:
                pieces.append(LineString(points[start : index + 1]))
                start = index
        result += [(piece, props) for piece in pieces if piece.length]
    return result


# 2.2 ΓΡΑΜΜΕΣ
def rows(entry: Entry, features: list[geo.Feature]) -> list[tuple[BaseGeometry, Row]]:
    kind = entry.kind
    region = REGION if entry.in_corfu else {}
    if kind in ("roads", "trails", "bicycle"):
        features = split_at_junctions(features)
    repeats = Counter(props["ID"] for _, props in features)
    order: Counter[str] = Counter()
    result = []
    for geom, props in features:
        known = region | props
        row = {key: str(known[key]) for key in KINDS[kind].fields if key in known}
        order[row["ID"]] += 1
        if repeats[row["ID"]] > 1:
            row["ID"] += f"{order[row['ID']]:03d}"
        if "LAT" in KINDS[kind].fields:
            spot = geom.representative_point()
            row["LAT"], row["LONG"] = f"{spot.y:.7f}", f"{spot.x:.7f}"
        result.append((geom, row))
    return result


# 3. ΜΟΡΦΕΣ
# 3.1 SHAPEFILE
def shapefile_zip(
    target: Path, fields: list[str], data: list[tuple[BaseGeometry, Row]]
) -> None:
    groups: dict[str, list[tuple[BaseGeometry, Row]]] = {}
    for geom, row in data:
        groups.setdefault(geom.geom_type.removeprefix("Multi"), []).append((geom, row))
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for shape_name, items in groups.items():
            stem = target.stem
            if len(groups) > 1:
                stem += f"_{shape_name.lower()}"
            files = {name: io.BytesIO() for name in ("shp", "shx", "dbf")}
            with shapefile.Writer(
                **files, shapeType=SHAPE_TYPES[shape_name], strict=True
            ) as writer:
                for name in fields:
                    texts = [row.get(name, "").encode() for _, row in items]
                    size = min(max(map(len, texts), default=1) or 1, MAX_TEXT)
                    writer.field(DBF_NAMES.get(name, name), "C", size=size)
                for geom, row in items:
                    writer.shape(geo.geometry_json(geom))
                    writer.record(*[row.get(name, "") for name in fields])
            content = {name: stream.getvalue() for name, stream in files.items()}
            content |= {"prj": WGS84.encode(), "cpg": b"UTF-8"}
            for suffix, body in content.items():
                info = zipfile.ZipInfo(f"{stem}.{suffix}", FIXED_DATE)
                archive.writestr(info, body, zipfile.ZIP_DEFLATED)


def used_fields(kind: str, data: list[tuple[BaseGeometry, Row]]) -> list[str]:
    return [name for name in KINDS[kind].fields if any(name in row for _, row in data)]


# 3.2 KML
def kml_text(points: Any) -> str:
    return " ".join(f"{x:.7f},{y:.7f}" for x, y in points)


def kml_shape(geom: BaseGeometry) -> str:
    pieces = []
    for part in geo.parts(orient_polygons(geom)):
        if part.geom_type == "Polygon":
            ring = "<LinearRing><coordinates>{}</coordinates></LinearRing>"
            body = f"<outerBoundaryIs>{ring.format(kml_text(part.exterior.coords))}</outerBoundaryIs>"
            for hole in part.interiors:
                body += f"<innerBoundaryIs>{ring.format(kml_text(hole.coords))}</innerBoundaryIs>"
        else:
            body = f"<coordinates>{kml_text(part.coords)}</coordinates>"
        pieces.append(f"<{part.geom_type}>{body}</{part.geom_type}>")
    if len(pieces) == 1:
        return pieces[0]
    return f"<MultiGeometry>{''.join(pieces)}</MultiGeometry>"


def kml_document(
    name: str, fields: list[str], data: list[tuple[BaseGeometry, Row]]
) -> str:
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<kml xmlns="http://www.opengis.net/kml/2.2"><Document>',
        f"<name>{escape(name)}</name>",
        f'<Schema name="{name}" id="{name}">',
        *[f'<SimpleField type="string" name={quoteattr(key)}/>' for key in fields],
        "</Schema>",
    ]
    for geom, row in data:
        label = next((row[key] for key in TITLE_FIELDS if row.get(key)), "")
        values = "".join(
            f"<SimpleData name={quoteattr(key)}>{escape(value)}</SimpleData>"
            for key, value in row.items()
        )
        lines.append(
            f"<Placemark><name>{escape(label)}</name>"
            f'<ExtendedData><SchemaData schemaUrl="#{name}">{values}</SchemaData>'
            f"</ExtendedData>{kml_shape(geom)}</Placemark>"
        )
    return "\n".join([*lines, "</Document></kml>\n"])


TITLE_FIELDS = (
    "NAME",
    "ST_NAME",
    "NAME_EL",
    "STN_NAME",
    "RT_Name",
    "TYPE",
    "ROAD_TYPE",
)


# 3.3 ΚΛΕΙΣΙΜΑΤΑ
def closures_json(data: list[tuple[BaseGeometry, Row]]) -> str:
    items = []
    for geom, row in data:
        line = " ".join(f"{y:.7f} {x:.7f}" for x, y in get_coordinates(geom))
        items.append(
            {
                "type": "Feature",
                "properties": row | {"POLYLINE": line},
                "geometry": geo.geometry_json(geom),
            }
        )
    return json.dumps(
        {"type": "FeatureCollection", "features": items}, ensure_ascii=False, indent=1
    )


# 4. ΠΑΚΕΤΑ
def package(entry: Entry) -> int:
    folder = OUTPUT / FOLDERS[entry.google] / entry.kind
    folder.mkdir(parents=True, exist_ok=True)
    data = rows(entry, geo.read(entry.file))
    if entry.kind == "closures":
        (folder / f"{entry.name}.geojson").write_text(
            closures_json(data), encoding="utf-8"
        )
        return len(data)
    fields = used_fields(entry.kind, data)
    shapefile_zip(folder / f"{entry.name}.zip", fields, data)
    (folder / f"{entry.name}.kml").write_text(
        kml_document(entry.name, fields, data), encoding="utf-8", newline="\n"
    )
    return len(data)


# 5. ΕΚΤΕΛΕΣΗ
def main() -> None:
    shutil.rmtree(OUTPUT, ignore_errors=True)
    total: Counter[str] = Counter()
    for entry in load():
        if entry.google in FOLDERS:
            count = package(entry)
            total[FOLDERS[entry.google]] += 1
            print(f"{FOLDERS[entry.google]}/{entry.kind}/{entry.name}: {count}")
    print(dict(total))


if __name__ == "__main__":
    main()
