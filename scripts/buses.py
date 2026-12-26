"""Draw the bus stops and the bus lines as GeoJSON maps.

Usage: python scripts/buses.py
It reads the CSV and JSON files of data/transit/ and rewrites the three maps beside
them. A line is drawn straight from stop to stop, because the routes of the buses
on the road are not known.
"""

import json
import tempfile
from collections.abc import Iterator
from pathlib import Path

import geo
from catalog import ROOT
from shapely.geometry import LineString

# 1. ΡΥΘΜΙΣΕΙΣ
FOLDER = ROOT / "data" / "transit"
CITY = "Αστικό ΚΤΕΛ Κέρκυρας"
INTERCITY = "Υπεραστικό ΚΤΕΛ Κέρκυρας"


# 2. ΣΤΑΣΕΙΣ
def stops(name: str, agency: str) -> Iterator[geo.Feature]:
    for point, row in geo.read_csv(FOLDER / f"{name}_bus_stops.csv"):
        props = {
            "ID": row["ID"],
            "STN_NAME": row["GR_NAME"],
            "STN_NAME_E": row["EN_NAME"],
            "AGENCY": agency,
            "STN_TYPE": "Bus stop",
            "LINE": row.get("LINES", ""),
        }
        yield point, {key: value for key, value in props.items() if value}


# 3. ΓΡΑΜΜΕΣ
def lines() -> Iterator[geo.Feature]:
    text = (FOLDER / "intercity_bus_lines.json").read_text(encoding="utf-8")
    for line, routes in json.loads(text).items():
        for number, (title, route) in enumerate(routes.items(), 1):
            points = [(stop["lng"], stop["lat"]) for stop in route["stops"]]
            name = title.removeprefix(f"{line}_").replace("  ", " - ")
            yield (
                LineString(points),
                {
                    "ID": f"{line}-{number:02d}",
                    "STN_NAME": f"{line} {name}",
                    "AGENCY": INTERCITY,
                    "STN_TYPE": "Bus line",
                    "LINE": line,
                    "ROUTE": name,
                    "DIRECTION": route["direction"],
                    "STOPS": len(points),
                },
            )


# 4. ΧΑΡΤΕΣ
def write(folder: Path) -> list[Path]:
    layers = {
        "city_bus_stops": stops("city", CITY),
        "intercity_bus_stops": stops("intercity", INTERCITY),
        "intercity_bus_lines": lines(),
    }
    return [geo.write_layer(folder / name, data) for name, data in layers.items()]


def outdated() -> Iterator[str]:
    """Name the maps that differ from the CSV and JSON files."""
    with tempfile.TemporaryDirectory() as folder:
        for fresh in write(Path(folder)):
            saved = FOLDER / fresh.name
            if not saved.exists() or saved.read_bytes() != fresh.read_bytes():
                yield fresh.name


# 5. ΕΚΤΕΛΕΣΗ
if __name__ == "__main__":
    for path in write(FOLDER):
        print(path.relative_to(ROOT).as_posix())
