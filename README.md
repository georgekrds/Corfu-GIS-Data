<img src="https://static.vecteezy.com/system/resources/previews/030/933/668/non_2x/doodle-freehand-drawing-of-corfu-island-map-free-png.png" alt="Corfu Island Outline" width="40px" align="right">

# Corfu Geospatial Data Repository

[![Open Data](https://img.shields.io/badge/Open-Data-00AC5B?style=flat&logo=opensearch&logoColor=white)]()
[![Formats](https://img.shields.io/badge/Formats-KML%20%7C%20CSV%20%7C%20SHP%20%7C%20XLSX-F7DF1E?style=flat&logo=json&logoColor=black)]()
[![GIS Tools](https://img.shields.io/badge/Tools-QGIS%20%7C%20Google%20Earth-589632?style=flat&logo=qgis&logoColor=white)]()
[![License](https://img.shields.io/badge/License-MIT-2D9F2D?style=flat)](LICENSE)

This repository serves as a centralized, open collection of **Geographic Information System (GIS)** datasets for the island of **Corfu (Kerkyra), Greece**.

> [!IMPORTANT]
> The datasets in this repository are provided for informational, research, and educational purposes. Always verify spatial accuracy and coordinate reference systems before using them in official engineering or navigation projects.

The goal of this project is to organize and maintain accessible geospatial layers covering Corfu's road networks, pedestrian trails, building footprints, public transit, coastal and water features, public spaces, municipal infrastructure, and seasonal traffic restrictions.

---

## 📂 Repository Structure

The repository separates **static** geographic features from **dynamic** time-dependent data, alongside municipal archives and reference schemas:

* **`static/`** — Permanent or slowly changing geographic and urban layers (organized into `csv/`, `kml/`, and `3D/` subfolders):
  * `boundaries/` — Administrative localities, Old Town boundaries, and Corfu Port limits.
  * `buildings/` — Building footprints across Corfu Town, Old Fortress (including 3D `.obj`/`.mtl`/`.u3d` models), Hospital, Airport, Port, Museums, and Mon Repos.
  * `environment/water features/` — Lagoons (Korission, Antinioti, Chalikiopoulou), rivers, canals (Contra Fossa), beaches, bays, capes, and marinas.
  * `public_spaces/` — Squares (Spianada, Liston, Saroko), parks, fortresses, sports pitches, parking areas, and nature reserves (Erimitis).
  * `roads/` — National roads (`EO23`, `EO24`, `EO25`), provincial road networks (`2201–2232`), junctions, and local road updates.
  * `trails/` — Pedestrian walkways, urban paths, bike lanes, and marked hiking trails across Corfu.
  * `utilities/` — Underground waste bin locations (`undergroundbins.csv`).
* **`dynamic/`** — Time-sensitive mobility and event datasets:
  * `restrictions/` — Seasonal and religious event road closures (e.g., Holy Week, Palm Sunday).
  * `transportation/public_transit/` — City bus (`corfu_city_bus`) and intercity bus (`corfu_intercity_bus`) stops and route lines.
* **`datasets/`** — Source archives and reference templates:
  * `ΑΡΧΕΙΟ ΔΗΜΟΥ/` — Municipal geospatial layers (contours, elevation/hillshade, Natura 2000 zones, archaeological sites, schools, KEP, street lights, public Wi-Fi, and EGSA87 shapefiles).
  * `EXAMPLES/` — Sample `KML` and `SHP` templates for GIS schema reference.

---

## 🗺️ Supported Formats & CRS

* **File Formats:** `.kml`, `.csv`, `.xlsx`, `.shp` (with `.dbf`, `.shx`, `.prj`, `.cpg` sidecars), `.json`, and 3D assets (`.obj`, `.mtl`, `.u3d`).
* **Coordinate Systems:** Primarily **WGS 84 (`EPSG:4326`)** for KML/CSV datasets and **GGRS87 / Greek Grid (`EPSG:2100` / EGSA87)** for municipal shapefiles.

---

## 🤝 Contributing

Contributions, corrections, and updated layers for Corfu are welcome:

1. **Report an issue:** Open an [Issue](../../issues) if you spot outdated road networks, coordinate offsets, or duplicate files.
2. **Submit data:** Fork the repository, place new files under the appropriate `static/` or `dynamic/` category, and open a **Pull Request** noting the data source and Coordinate Reference System (CRS).

---

## 📄 License

Distributed under the [MIT License](LICENSE).
