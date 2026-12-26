"""Check every file of the repository. The CI runs this on each push.

Usage: python scripts/check.py
"""

import json
import re
import sys
import zipfile
from collections.abc import Iterator
from pathlib import Path
from xml.etree import ElementTree

import buses
import easter
import geo
from catalog import PACKAGES, READMES, ROOT, SOURCES, Entry, load, render
from schema import (
    CORFU_BOX,
    KINDS,
    MAX_FILE_MB,
    OWNER,
    PRIVATE_FIELDS,
    WARN_FILE_MB,
)
from shapely import get_coordinates

# 1. ΡΥΘΜΙΣΕΙΣ
FOLDERS = (
    "closures",
    "data",
    "docs",
    "models",
    "other_places",
    "packages",
    "scripts",
)
SNAKE = re.compile(r"[a-z0-9]+(?:[_.-][a-z0-9]+)*")
FREE_NAMES = {"README.md"}
SHAPEFILE = (".shp", ".shx", ".dbf", ".prj")
MB = 2**20


# 2. ΑΡΧΕΙΑ
# 2.1 ΛΙΣΤΑ
def files() -> Iterator[Path]:
    for folder in FOLDERS:
        for path in sorted((ROOT / folder).rglob("*")):
            if "__pycache__" not in path.parts:
                yield path


# 2.2 ΟΝΟΜΑΤΑ
def check_name(path: Path) -> Iterator[str]:
    if path.name not in FREE_NAMES and not SNAKE.fullmatch(path.name):
        yield "use lowercase English letters, digits and _ in names"


# 2.3 ΜΕΓΕΘΟΣ
def check_size(path: Path) -> Iterator[str]:
    size = path.stat().st_size / MB
    if path.suffix == ".geojson" and path.stat().st_size > geo.MAP_BYTES:
        yield "over 10 MB, GitHub does not draw it; save it with convert.py"
    if size > MAX_FILE_MB:
        yield f"{size:.0f} MB, GitHub refuses files over {MAX_FILE_MB} MB"
    elif size > WARN_FILE_MB:
        print(f"note: {path.relative_to(ROOT)} is {size:.0f} MB")


# 2.4 ΑΝΟΙΓΜΑ
def check_opens(path: Path) -> Iterator[str]:
    suffix = path.suffix.lower()
    try:
        if suffix in (".geojson", ".json"):
            json.loads(path.read_text(encoding="utf-8"))
        elif suffix == ".csv":
            path.read_text(encoding="utf-8")
        elif suffix == ".kml":
            ElementTree.parse(path)
        elif suffix in (".kmz", ".zip"):
            with zipfile.ZipFile(path) as archive:
                if broken := archive.testzip():
                    yield f"damaged content: {broken}"
        elif suffix == ".shp":
            missing = [end for end in SHAPEFILE if not path.with_suffix(end).exists()]
            if missing:
                yield f"incomplete shapefile, missing {', '.join(missing)}"
    except (ValueError, ElementTree.ParseError, zipfile.BadZipFile) as error:
        yield f"does not open: {error}"


# 3. ΔΕΔΟΜΕΝΑ
# 3.1 ΣΤΟΙΧΕΙΑ
def check_feature(entry: Entry, geom: geo.BaseGeometry, props: dict) -> Iterator[str]:
    kind = KINDS[entry.kind]
    name = props.get("ID", "feature without ID")
    if not props.get("ID"):
        yield "feature without ID"
    if private := set(PRIVATE_FIELDS) & set(props):
        yield f"{name}: personal data {sorted(private)}"
    texts = {key: value for key, value in props.items() if isinstance(value, str)}
    if owners := [key for key, value in texts.items() if OWNER.search(value)]:
        yield f"{name}: owner of a building in {owners}"
    if geom.is_empty or not geom.is_valid:
        yield f"{name}: broken geometry"
        return
    if geom.has_z:
        yield f"{name}: remove the height values"
    if wrong := {part.geom_type for part in geo.parts(geom)} - set(kind.shapes):
        yield f"{name}: {sorted(wrong)} not allowed in {entry.kind}"
    if entry.in_corfu:
        west, south, east, north = CORFU_BOX
        points = get_coordinates(geom)
        if not all(west < x < east and south < y < north for x, y in points):
            yield f"{name}: outside Corfu"
    if entry.package == "ready":
        if missing := [key for key in kind.required if not props.get(key)]:
            yield f"{name}: fill in {missing}"
        for key, allowed in kind.allowed.items():
            if key in props and props[key] not in allowed:
                yield f"{name}: {key} cannot be {props[key]!r}"


# 3.2 ΣΤΡΩΜΑ
def check_dataset(entry: Entry) -> Iterator[str]:
    seen: set[str | None] = set()
    for geom, props in geo.read(entry.file):
        yield from check_feature(entry, geom, props)
        code = props.get("ID")
        if code and code in seen:
            yield f"{code}: ID used twice"
        seen.add(code)


# 3.3 ΣΤΑΣΕΙΣ
def check_stops(path: Path) -> Iterator[str]:
    west, south, east, north = CORFU_BOX
    for geom, row in geo.read_csv(path):
        if not row.get("ID"):
            yield f"stop at {geom.y}, {geom.x}: without ID"
        if not (west < geom.x < east and south < geom.y < north):
            yield f"stop {row.get('ID')}: outside Corfu"


# 4. ΚΑΤΑΛΟΓΟΣ
def check_catalog(entries: list[Entry]) -> Iterator[str]:
    listed = {entry.path for entry in entries}
    suffixes = {".geojson", ".csv", ".json", ".kmz", ".kml"}
    for folder in ("closures", "data", "other_places"):
        for path in (ROOT / folder).rglob("*"):
            name = path.relative_to(ROOT).as_posix()
            parent = name.rpartition("/")[0]
            known = {name, parent} & listed or name == "data/catalog.csv"
            if path.suffix in suffixes and not known:
                yield f"{name}: add a row to data/catalog.csv"
    for entry in entries:
        if not entry.file.exists():
            yield f"{entry.path}: listed in data/catalog.csv but missing"
        if entry.kind not in KINDS:
            yield f"{entry.path}: unknown folder {entry.kind}"
        if entry.source not in SOURCES or entry.package not in PACKAGES:
            yield f"{entry.path}: unknown source or package value"
    for readme in READMES:
        if render(readme) != readme.read_text(encoding="utf-8"):
            yield f"{readme.name}: run python scripts/catalog.py to refresh the tables"
    for script in (buses, easter):
        source, command = script.FOLDER.relative_to(ROOT).as_posix(), script.__name__
        try:
            for name in script.outdated():
                yield f"{source}/{name}: run python scripts/{command}.py"
        except (KeyError, ValueError) as error:
            yield f"{source}: {command}.py cannot read the files, {error!r}"


# 5. ΕΚΤΕΛΕΣΗ
def problems() -> Iterator[str]:
    entries = load()
    yield from check_catalog(entries)
    for path in files():
        found = list(check_name(path))
        if path.is_file():
            found += [*check_size(path), *check_opens(path)]
        yield from (f"{path.relative_to(ROOT).as_posix()}: {item}" for item in found)
    for entry in entries:
        is_map = entry.file.is_dir() or entry.file.suffix == ".geojson"
        if is_map and entry.file.exists():
            yield from (f"{entry.path}: {item}" for item in check_dataset(entry))
        elif entry.path.endswith("_stops.csv"):
            yield from (f"{entry.path}: {item}" for item in check_stops(entry.file))


def main() -> None:
    found = list(problems())
    print("\n".join(found[:200]))
    print(f"{len(found)} problems")
    sys.exit(bool(found))


if __name__ == "__main__":
    main()
