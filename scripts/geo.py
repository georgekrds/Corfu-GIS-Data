"""Read map exports (CSV, KML, KMZ, GeoJSON) and write tidy GeoJSON."""

import csv
import hashlib
import html
import json
import math
import re
import tempfile
import zipfile
from collections.abc import Iterable, Iterator
from pathlib import Path
from typing import IO, Any
from xml.etree import ElementTree

from shapely import (
    force_2d,
    from_wkt,
    make_valid,
    orient_polygons,
    set_precision,
    transform,
)
from shapely.geometry import (
    GeometryCollection,
    LineString,
    MultiLineString,
    MultiPoint,
    MultiPolygon,
    Point,
    Polygon,
    mapping,
    shape,
)
from shapely.geometry.base import BaseGeometry

Feature = tuple[BaseGeometry, dict[str, Any]]

# 1. ΡΥΘΜΙΣΕΙΣ
csv.field_size_limit(10**9)
DECIMALS = 7
MAP_BYTES = 10_000_000
PART_BYTES = 9_000_000
MULTI = {"Point": MultiPoint, "LineString": MultiLineString, "Polygon": MultiPolygon}
GEOSERVER_ROW = re.compile(
    r'atr-name">([^<]*)</span>:</strong>\s*<span class="atr-value">([^<]*)'
)


# 2. ΓΕΩΜΕΤΡΙΑ
# 2.1 ΤΜΗΜΑΤΑ
def parts(geom: BaseGeometry) -> Iterator[BaseGeometry]:
    if hasattr(geom, "geoms"):
        for part in geom.geoms:
            yield from parts(part)
    elif not geom.is_empty:
        yield geom


# 2.2 ΟΜΑΔΟΠΟΙΗΣΗ
def by_shape(geom: BaseGeometry, shapes: Iterable[str]) -> list[BaseGeometry]:
    groups: dict[str, list[BaseGeometry]] = {}
    for part in parts(force_2d(geom)):
        if part.geom_type in shapes:
            groups.setdefault(part.geom_type, []).append(part)
    return [
        found[0] if len(found) == 1 else MULTI[kind](found)
        for kind, found in groups.items()
    ]


# 2.3 ΣΤΡΟΓΓΥΛΟΠΟΙΗΣΗ
def rounded(value: Any) -> Any:
    if isinstance(value, float):
        return round(value, DECIMALS)
    return [rounded(item) for item in value]


def geometry_json(geom: BaseGeometry) -> dict[str, Any]:
    return {
        "type": geom.geom_type,
        "coordinates": rounded(mapping(orient_polygons(geom))["coordinates"]),
    }


# 2.4 ΕΠΙΣΚΕΥΗ
def settled(geom: BaseGeometry, decimals: int = DECIMALS) -> BaseGeometry:
    """Round the coordinates as the file will, and repair areas that break."""
    result = shape(geometry_json(geom))
    if decimals < DECIMALS:
        result = transform(result, lambda points: points.round(decimals))
    if result.is_valid:
        return result
    repaired = make_valid(result, method="structure", keep_collapsed=False)
    return by_shape(set_precision(repaired, 10**-decimals), ("Polygon",))[0]


# 2.5 ΤΑΥΤΟΤΗΤΑ
def stable_id(dataset: str, geom: BaseGeometry) -> str:
    text = dataset + json.dumps(geometry_json(geom))
    return "CFU" + hashlib.sha256(text.encode()).hexdigest()[:8].upper()


# 3. ΑΝΑΓΝΩΣΗ
# 3.1 CSV
def read_csv(path: Path) -> Iterator[Feature]:
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for number, row in enumerate(csv.DictReader(stream), 2):
            row = {
                key.strip(): value.strip()
                for key, value in row.items()
                if key and value and value.strip()
            }
            if not row:
                continue
            wkt = row.pop("WKT", None)
            try:
                geom = (
                    from_wkt(wkt)
                    if wkt
                    else Point(float(row["LONG"]), float(row["LAT"]))
                )
            except Exception as error:
                raise ValueError(
                    f"{path.name}, row {number}: unreadable geometry ({error})"
                ) from error
            yield geom, row


# 3.2 KML
def tag(node: ElementTree.Element) -> str:
    return node.tag.rsplit("}", 1)[-1]


def kml_ring(node: ElementTree.Element) -> list[tuple[float, float]]:
    text = next(
        child.text or "" for child in node.iter() if tag(child) == "coordinates"
    )
    pairs = (item.split(",") for item in text.split())
    return [(float(pair[0]), float(pair[1])) for pair in pairs]


def kml_geometry(node: ElementTree.Element) -> BaseGeometry | None:
    kind = tag(node)
    if kind == "Point":
        return Point(kml_ring(node)[0])
    if kind == "LineString":
        return LineString(kml_ring(node))
    if kind == "Polygon":
        outer = next(child for child in node if tag(child) == "outerBoundaryIs")
        inner = [child for child in node if tag(child) == "innerBoundaryIs"]
        return Polygon(kml_ring(outer), [kml_ring(child) for child in inner])
    if kind == "MultiGeometry":
        found = [geom for geom in map(kml_geometry, node) if geom]
        return found[0] if len(found) == 1 else GeometryCollection(found)
    return None


def kml_properties(placemark: ElementTree.Element) -> dict[str, str]:
    props: dict[str, str] = {}
    description = ""
    for node in placemark.iter():
        kind, text = tag(node), (node.text or "").strip()
        if kind == "Data":
            text = "".join(
                child.text or "" for child in node if tag(child) == "value"
            ).strip()
        if kind == "description":
            description = html.unescape(text)
        elif kind in ("name", "Data", "SimpleData") and text:
            props[node.get("name") or "name"] = text
    if rows := GEOSERVER_ROW.findall(description):
        props.update(
            {
                key.strip(): html.unescape(value).strip()
                for key, value in rows
                if value.strip()
            }
        )
    elif description and len(props) < 2:
        props["description"] = description
    return props


def read_kml(stream: IO[bytes]) -> Iterator[Feature]:
    for _, node in ElementTree.iterparse(stream):
        if tag(node) != "Placemark":
            continue
        found = [geom for geom in map(kml_geometry, node) if geom]
        if found:
            yield (
                found[0] if len(found) == 1 else GeometryCollection(found),
                kml_properties(node),
            )
        node.clear()


# 3.3 GEOJSON
def read_geojson(path: Path) -> Iterator[Feature]:
    for item in json.loads(path.read_text(encoding="utf-8"))["features"]:
        yield shape(item["geometry"]), item["properties"]


# 3.4 ΕΠΙΛΟΓΗ
def layer_files(path: Path) -> list[Path]:
    """Give the files of a layer: one file, or the numbered parts of a folder."""
    if path.is_dir():
        return sorted(
            path.glob("part_*.geojson"), key=lambda item: int(item.stem.split("_")[1])
        )
    return [path]


def read(path: Path) -> list[Feature]:
    if path.is_dir():
        return [item for part in layer_files(path) for item in read_geojson(part)]
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return list(read_csv(path))
    if suffix in (".geojson", ".json"):
        return list(read_geojson(path))
    if suffix == ".kml":
        with path.open("rb") as stream:
            return list(read_kml(stream))
    if suffix == ".kmz":
        with zipfile.ZipFile(path) as archive:
            name = next(
                item for item in archive.namelist() if item.lower().endswith(".kml")
            )
            with archive.open(name) as stream:
                return list(read_kml(stream))
    raise ValueError(f"{path.name}: use CSV, KML, KMZ or GeoJSON")


# 4. ΕΓΓΡΑΦΗ
# 4.1 ΑΡΧΕΙΟ
def feature_line(geom: BaseGeometry, props: dict[str, Any]) -> str:
    return json.dumps(
        {"type": "Feature", "properties": props, "geometry": geometry_json(geom)},
        ensure_ascii=False,
        separators=(",", ":"),
    )


def write_lines(path: Path, name: str, lines: list[str]) -> None:
    head = f'{{"type":"FeatureCollection","name":"{name}","features":[\n'
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(head + ",\n".join(lines) + "\n]}\n", encoding="utf-8", newline="\n")


def write_geojson(path: Path, features: Iterable[Feature]) -> None:
    write_lines(path, path.stem, [feature_line(*item) for item in features])


# 4.2 ΚΟΜΜΑΤΙΑ
def write_layer(base: Path, features: Iterable[Feature]) -> Path:
    """Write base.geojson, or base/part_1.geojson and so on from north to south.

    GitHub draws a map only when the file is under 10 MB.
    """
    features = list(features)
    single = base.with_name(base.name + ".geojson")
    lines = [feature_line(*item) for item in features]
    sizes = [len(line.encode()) + 2 for line in lines]
    count = math.ceil(sum(sizes) / PART_BYTES)
    base.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=base.parent) as folder:
        fresh = Path(folder) / "new" / (single.name if count <= 1 else base.name)
        kept = Path(folder) / "old"
        kept.mkdir()
        if count <= 1:
            write_lines(fresh, base.name, lines)
        else:
            write_parts(fresh, features, lines, sizes, count)
        old = [path for path in (base, single) if path.exists()]
        try:
            for path in old:
                path.rename(kept / path.name)
            return fresh.rename(base.parent / fresh.name)
        except OSError:
            for path in old:
                if not path.exists():
                    (kept / path.name).rename(path)
            raise


# 4.3 ΜΟΙΡΑΣΜΑ
def write_parts(
    folder: Path,
    features: list[Feature],
    lines: list[str],
    sizes: list[int],
    count: int,
) -> None:
    order = sorted(range(len(lines)), key=lambda index: -features[index][0].bounds[3])
    parts: list[list[str]] = [[] for _ in range(count)]
    done = 0
    for index in order:
        parts[min(done * count // sum(sizes), count - 1)].append(lines[index])
        done += sizes[index]
    for number, part in enumerate(parts, 1):
        write_lines(folder / f"part_{number}.geojson", f"{folder.name}_{number}", part)
