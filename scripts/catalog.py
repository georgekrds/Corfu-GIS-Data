"""List of datasets (data/catalog.csv) and the tables of the two README files.

Usage: python scripts/catalog.py
Rewrites the tables of README.md and README.en.md from data/catalog.csv.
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
START, END = "<!-- datasets:start -->", "<!-- datasets:end -->"

# 2. ΤΙΜΕΣ
SOURCES = {
    "Municipality of Corfu": "Δήμος Κέρκυρας",
    "Ministry of Infrastructure and Transport": "Υπουργείο Υποδομών και Μεταφορών",
    "Own work": "Δική μου δουλειά",
    "Unknown": "Άγνωστη",
}
PACKAGES = ("ready", "reference", "none")


@dataclass(frozen=True)
class Text:
    greek: bool
    header: str
    elsewhere: str


READMES = {
    ROOT / "README.md": Text(
        True, "| Χάρτης | Για άλλα προγράμματα | Πηγή |", "Εκτός Κέρκυρας"
    ),
    ROOT / "README.en.md": Text(
        False, "| Map | For other programs | Source |", "Outside Corfu"
    ),
}


# 3. ΕΓΓΡΑΦΗ
@dataclass(frozen=True)
class Entry:
    path: str
    title_en: str
    title_el: str
    source: str
    licence: str
    package: str
    notes: str

    @property
    def file(self) -> Path:
        return ROOT / self.path

    @property
    def kind(self) -> str:
        if self.path.startswith("closures/"):
            return "closures"
        return self.file.parent.name

    @property
    def name(self) -> str:
        return self.file.stem

    @property
    def package_folder(self) -> str:
        parent = self.path.removeprefix("data/").rpartition("/")[0]
        return f"{self.package}/{parent}"

    @property
    def in_corfu(self) -> bool:
        return not self.path.startswith("other_places/")


# 4. ΑΝΑΓΝΩΣΗ
def load() -> list[Entry]:
    with CATALOG.open(encoding="utf-8", newline="") as stream:
        reader = csv.DictReader(stream)
        expected = [item.name for item in fields(Entry)]
        if reader.fieldnames != expected:
            raise ValueError(f"catalog.csv needs the columns {expected}")
        return [Entry(**row) for row in reader]


# 5. README
def package_cell(item: Entry) -> str:
    if item.package == "none":
        return ""
    folder = f"packages/{item.package_folder}"
    if item.kind == "closures":
        return f"[GeoJSON]({folder}/{item.name}.geojson)"
    links = f"[Shapefile]({folder}/{item.name}.zip)"
    if item.package == "ready":
        links += f" · [KMZ]({folder}/{item.name}.kmz)"
    return links


def table(text: Text, heading: str, group: list[Entry]) -> Iterator[str]:
    yield f"<details>\n<summary>{heading} ({len(group)})</summary>\n"
    yield text.header
    yield "| :--- | :--- | :--- |"
    for item in sorted(group, key=lambda entry: entry.path):
        title = item.title_el if text.greek else item.title_en
        source = SOURCES[item.source] if text.greek else item.source
        yield f"| [{title}]({item.path}) | {package_cell(item)} | {source} |"
    yield "\n</details>\n"


def tables(text: Text, entries: list[Entry]) -> Iterator[str]:
    for kind, spec in KINDS.items():
        group = [item for item in entries if item.in_corfu and item.kind == kind]
        if group:
            title = spec.title_el if text.greek else spec.title
            yield from table(text, f"<b>{kind}</b> · {title}", group)
    elsewhere = [item for item in entries if not item.in_corfu]
    yield from table(text, f"<b>other_places</b> · {text.elsewhere}", elsewhere)


def render(readme: Path) -> str:
    """Give the text of a README with fresh tables."""
    block = "\n".join([START, "", *tables(READMES[readme], load()), END])
    pattern = re.escape(START) + ".*?" + re.escape(END)
    old = readme.read_text(encoding="utf-8")
    return re.sub(pattern, lambda _: block, old, count=1, flags=re.DOTALL)


# 6. ΕΚΤΕΛΕΣΗ
if __name__ == "__main__":
    for path in READMES:
        path.write_text(render(path), encoding="utf-8", newline="\n")
