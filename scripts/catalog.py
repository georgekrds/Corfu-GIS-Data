"""List of datasets (data/catalog.csv) and the tables of the README.

Usage: python scripts/catalog.py
Rewrites the dataset tables of README.md from data/catalog.csv.
"""

import csv
import re
from collections.abc import Iterator
from dataclasses import dataclass, fields
from pathlib import Path

from schema import KINDS

# 1. ΔΙΑΔΡΟΜΕΣ
ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "data" / "catalog.csv"
README = ROOT / "README.md"
START, END = "<!-- datasets:start -->", "<!-- datasets:end -->"

# 2. ΤΙΜΕΣ
SOURCES = (
    "OpenStreetMap",
    "Municipality of Corfu",
    "Own work",
    "Bus operator",
    "Unknown",
)
GOOGLE = {"yes": "✅", "check rights": "⚠️", "no": "➖"}


# 3. ΕΓΓΡΑΦΗ
@dataclass(frozen=True)
class Entry:
    path: str
    title_en: str
    title_el: str
    source: str
    licence: str
    google: str
    notes: str

    @property
    def file(self) -> Path:
        return ROOT / self.path

    @property
    def kind(self) -> str:
        return self.file.parent.name

    @property
    def name(self) -> str:
        return self.file.stem

    @property
    def in_corfu(self) -> bool:
        return self.path.startswith("data/")


# 4. ΑΝΑΓΝΩΣΗ
def load() -> list[Entry]:
    with CATALOG.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        expected = [item.name for item in fields(Entry)]
        if reader.fieldnames != expected:
            raise ValueError(f"catalog.csv needs the columns {expected}")
        return [Entry(**row) for row in reader]


# 5. README
def table(heading: str, group: list[Entry]) -> Iterator[str]:
    yield f"<details>\n<summary>{heading} ({len(group)})</summary>\n"
    yield "| Dataset | Τίτλος | Source | Google |"
    yield "| :--- | :--- | :--- | :---: |"
    for item in sorted(group, key=lambda entry: entry.path):
        yield (
            f"| [{item.title_en}]({item.path}) | {item.title_el} "
            f"| {item.source} | {GOOGLE[item.google]} |"
        )
    yield "\n</details>\n"


def tables(entries: list[Entry]) -> Iterator[str]:
    for kind, spec in KINDS.items():
        group = [item for item in entries if item.in_corfu and item.kind == kind]
        if group:
            yield from table(f"<b>{kind}</b> · {spec.title}", group)
    elsewhere = [item for item in entries if not item.in_corfu]
    yield from table("<b>other_places</b> · Outside Corfu", elsewhere)


def render(text: str) -> str:
    block = "\n".join([START, "", *tables(load()), END])
    pattern = re.escape(START) + ".*?" + re.escape(END)
    return re.sub(pattern, lambda _: block, text, count=1, flags=re.DOTALL)


# 6. ΕΚΤΕΛΕΣΗ
if __name__ == "__main__":
    README.write_text(
        render(README.read_text(encoding="utf-8")), encoding="utf-8", newline="\n"
    )
