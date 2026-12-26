"""Write the road closures of Orthodox Easter for each year.

Usage: python scripts/easter.py
It reads the streets of closures/streets.geojson and rewrites a folder for each year,
for example closures/2027/. The streets are the same every year. The dates follow
Orthodox Easter. The folder of 2024 holds the closures of that year as they were.
"""

import tempfile
from collections.abc import Iterator
from datetime import date, datetime, time, timedelta, timezone
from pathlib import Path
from typing import NamedTuple

import geo
from catalog import ROOT

# 1. ΡΥΘΜΙΣΕΙΣ
FOLDER = ROOT / "closures"
STREETS = FOLDER / "streets.geojson"
YEARS = range(2026, 2038)
SUMMER_TIME = timezone(timedelta(hours=3))


# 1.1 ΩΡΕΣ
class Period(NamedTuple):
    days_before_easter: int
    opening: int
    ending: int


HOURS = {
    "palm_sunday": [Period(7, 6, 15)],
    "holy_week": [
        Period(3, 18, 24),
        Period(2, 14, 24),
        Period(1, 7, 14),
        Period(1, 19, 24),
    ],
}


# 2. ΗΜΕΡΟΜΗΝΙΕΣ
# 2.1 ΠΑΣΧΑ
def easter(year: int) -> date:
    """Give the date of Orthodox Easter, for the years 1900 to 2099."""
    moon = (19 * (year % 19) + 15) % 30
    sunday = (2 * (year % 4) + 4 * (year % 7) - moon + 34) % 7
    month, day = divmod(moon + sunday + 114, 31)
    return date(year, month, day + 1) + timedelta(days=13)


# 2.2 ΩΡΑ
def moment(year: int, days_before_easter: int, hour: int) -> str:
    day = easter(year) - timedelta(days=days_before_easter)
    start = datetime.combine(day, time(), SUMMER_TIME)
    return (start + timedelta(hours=hour)).isoformat()


# 3. ΚΛΕΙΣΙΜΑΤΑ
def closures(year: int, event: str) -> Iterator[geo.Feature]:
    title = event.replace("_", " ").title()
    streets = geo.read(STREETS)
    for period in HOURS[event]:
        start = moment(year, period.days_before_easter, period.opening)
        end = moment(year, period.days_before_easter, period.ending)
        for line, _ in streets:
            yield (
                line,
                {
                    "ID": geo.stable_id(event + start, line),
                    "TYPE": "INCIDENT_ROAD_CLOSED",
                    "DIRECTION": "BOTH_DIRECTIONS",
                    "START_TIME": start,
                    "END_TIME": end,
                    "DESCRIPTION": f"Road closed for the {title} events",
                },
            )


# 4. ΑΡΧΕΙΑ
def write(folder: Path) -> list[Path]:
    return [
        geo.write_layer(folder / str(year) / f"{event}_{year}", closures(year, event))
        for year in YEARS
        for event in HOURS
    ]


def outdated() -> Iterator[str]:
    """Name the files that differ from the streets and the hours."""
    with tempfile.TemporaryDirectory() as folder:
        for fresh in write(Path(folder)):
            name = fresh.relative_to(folder).as_posix()
            saved = FOLDER / name
            if not saved.exists() or saved.read_bytes() != fresh.read_bytes():
                yield name


# 5. ΕΚΤΕΛΕΣΗ
if __name__ == "__main__":
    for path in write(FOLDER):
        print(path.relative_to(ROOT).as_posix())
