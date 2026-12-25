<img src="https://static.vecteezy.com/system/resources/previews/030/933/668/non_2x/doodle-freehand-drawing-of-corfu-island-map-free-png.png" alt="Corfu Island Outline" width="40px" align="right">

# Corfu Geospatial Data Repository

[![Check data](https://github.com/georgekrds/Corfu-GIS-Data/actions/workflows/check.yml/badge.svg)](https://github.com/georgekrds/Corfu-GIS-Data/actions/workflows/check.yml)
[![Formats](https://img.shields.io/badge/Formats-GeoJSON%20%7C%20KMZ%20%7C%20CSV-F7DF1E?style=flat&logo=json&logoColor=black)](data/)
[![GIS Tools](https://img.shields.io/badge/Tools-QGIS%20%7C%20Google%20Earth%20%7C%20Python-589632?style=flat&logo=qgis&logoColor=white)](#-look-at-the-data)
[![Licence](https://img.shields.io/badge/Licence-depends%20on%20the%20source-2D9F2D?style=flat)](#-licence)

This repository is an open collection of map layers for the island of **Corfu (Kerkyra), Greece**. It covers roads, trails, buildings, water, parks, public transport, and municipal infrastructure.

![Two maps drawn from the layers of this repository. The left map shows the whole island with roads, bus stops, and contour lines. The right map shows Corfu town with buildings, city walls, parks, and paths.](docs/images/corfu_overview.png)

> [!IMPORTANT]
> The layers are for information, research, and education. Check the accuracy of a layer before you use it in an engineering or navigation project.

---

## 👀 Look at the data

- **On GitHub.** Open any `.geojson` file in [data/](data/). GitHub draws it on a map.
- **In QGIS.** Drag a `.geojson` or `.kmz` file into the QGIS window.
- **In Google Earth.** Open Google Earth in the browser and [import](https://developers.google.com/maps/documentation/earth/import-data) the `.geojson` file.
- **In My Maps.** My Maps does not read GeoJSON. [Build the KML files](docs/google_upload.md#build-the-files) first.

---

## 📂 Repository structure

```mermaid
flowchart TD
    repo(["Corfu-GIS-Data"])

    subgraph clean ["data"]
        direction TB
        move["roads, trails, bicycle,<br>parking, closures, transit"]
        land["buildings, parks, water,<br>poi, boundaries"]
        rest["other: terrain, utilities,<br>archaeology"]
        move ~~~ land ~~~ rest
    end

    subgraph support ["more folders"]
        direction TB
        raw["<b>raw</b><br>exports as downloaded"]
        other["<b>other_places</b><br>Athens, Greece"]
        docs["<b>docs</b><br>guides, maps, road signs"]
        raw ~~~ other ~~~ docs
    end

    subgraph tools ["tools and samples"]
        direction TB
        scripts["<b>scripts</b><br>convert, check, export"]
        models["<b>models</b><br>3D Old Fortress"]
        examples["<b>examples</b><br>Google sample files"]
        scripts ~~~ models ~~~ examples
    end

    repo --> clean
    repo --> support
    repo --> tools

    classDef main fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef leaf fill:#f1f5f9,stroke:#94a3b8,color:#0f172a
    class move,land,rest main
    class raw,other,docs,scripts,models,examples leaf
```

Each folder inside `data/` holds one [Google Maps Content Partners data type](https://support.google.com/mapcontentpartners/answer/144284). The folder decides the field names and the allowed shapes of its layers.

| Folder | What it holds |
| :--- | :--- |
| [data/](data/) | One file per layer, listed in [catalog.csv](data/catalog.csv) with its source and licence |
| [raw/](raw/) | OpenStreetMap exports and older versions that contain more than the clean layers |
| [other_places/](other_places/) | Layers outside Corfu, in the same folder layout |
| [models/old_fortress/](models/old_fortress/) | 3D model of the Old Fortress from drone photos |
| [docs/](docs/) | Guides, study maps, airport plans, and [road signs](docs/road_signs/) |
| [examples/google_samples/](examples/google_samples/) | The sample files that Google gives to its partners |
| [scripts/](scripts/) | Python tools that convert, check, and export the layers |

The files moved in December 2026. [docs/renamed_files.csv](docs/renamed_files.csv) gives the new place of every old file.

---

## 🧭 Layers

The last column shows whether you may send the layer to Google:

- ✅ Own work, ready to upload.
- ⚠️ Someone else holds the rights. [Read this first](docs/google_upload.md#check-your-rights).
- ➖ Google does not take this type of layer.

<!-- datasets:start -->

<details>
<summary><b>bicycle</b> · Bicycle facilities (2)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Corfu town cycleways](data/bicycle/corfu_town_cycleways.geojson) | Ποδηλατόδρομοι πόλης Κέρκυρας | OpenStreetMap | ⚠️ |
| [Old Port shared paths](data/bicycle/old_port_shared_paths.geojson) | Κοινόχρηστες διαδρομές Παλαιού Λιμανιού | OpenStreetMap | ⚠️ |

</details>

<details>
<summary><b>boundaries</b> · Political and postal boundaries (2)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Localities and suburbs](data/boundaries/localities.geojson) | Συνοικίες και τοπωνύμια | OpenStreetMap | ➖ |
| [Municipal communities (Kallikratis)](data/boundaries/municipal_communities.geojson) | Κοινότητες (Καλλικράτης) | Municipality of Corfu | ➖ |

</details>

<details>
<summary><b>buildings</b> · Building footprints (11)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Airport buildings](data/buildings/airport_buildings.geojson) | Κτίρια αεροδρομίου | OpenStreetMap | ⚠️ |
| [Aqualand buildings](data/buildings/aqualand_buildings.geojson) | Κτίρια Aqualand | OpenStreetMap | ⚠️ |
| [Corfu port buildings](data/buildings/corfu_port_buildings.geojson) | Κτίρια λιμανιού Κέρκυρας | OpenStreetMap | ⚠️ |
| [Corfu town buildings](data/buildings/corfu_town_buildings.geojson) | Κτίρια πόλης Κέρκυρας | OpenStreetMap | ⚠️ |
| [General Hospital buildings](data/buildings/hospital_buildings.geojson) | Κτίρια Γενικού Νοσοκομείου | OpenStreetMap | ⚠️ |
| [Landmark buildings of Corfu town](data/buildings/landmark_buildings.geojson) | Σημαντικά κτίρια πόλης Κέρκυρας | OpenStreetMap | ⚠️ |
| [Mon Repos buildings](data/buildings/mon_repos_buildings.geojson) | Κτίρια Μον Ρεπό | OpenStreetMap | ⚠️ |
| [National Stadium buildings](data/buildings/national_stadium_buildings.geojson) | Κτίρια Εθνικού Σταδίου | OpenStreetMap | ⚠️ |
| [Old city walls](data/buildings/old_city_walls.geojson) | Τείχη Παλαιάς Πόλης | OpenStreetMap | ⚠️ |
| [Old Fortress buildings](data/buildings/old_fortress_buildings.geojson) | Κτίρια Παλαιού Φρουρίου | OpenStreetMap | ⚠️ |
| [Spianada buildings and monuments](data/buildings/spianada_buildings.geojson) | Κτίρια και μνημεία Σπιανάδας | OpenStreetMap | ⚠️ |

</details>

<details>
<summary><b>closures</b> · Road closures (2)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Holy Week road closures 2024](data/closures/holy_week_2024.geojson) | Κλειστοί δρόμοι Μεγάλης Εβδομάδας 2024 | OpenStreetMap | ➖ |
| [Palm Sunday road closures 2024](data/closures/palm_sunday_2024.geojson) | Κλειστοί δρόμοι Κυριακής των Βαΐων 2024 | OpenStreetMap | ➖ |

</details>

<details>
<summary><b>parking</b> · Parking features (2)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [General Hospital parking](data/parking/hospital_parking.geojson) | Στάθμευση Γενικού Νοσοκομείου | OpenStreetMap | ⚠️ |
| [Parking areas](data/parking/parking_areas.geojson) | Χώροι στάθμευσης | OpenStreetMap | ⚠️ |

</details>

<details>
<summary><b>parks</b> · Parks and protected areas (11)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Beaches](data/parks/beaches.geojson) | Παραλίες | OpenStreetMap | ⚠️ |
| [Cemeteries](data/parks/cemeteries.geojson) | Κοιμητήρια | OpenStreetMap | ⚠️ |
| [Fortresses](data/parks/fortresses.geojson) | Φρούρια | OpenStreetMap | ⚠️ |
| [Grass and woodland](data/parks/green_spaces.geojson) | Χώροι πρασίνου και δάση | OpenStreetMap | ➖ |
| [Natura 2000 sites](data/parks/natura_2000_sites.geojson) | Περιοχές Natura 2000 | Municipality of Corfu | ⚠️ |
| [Erimitis and Lefkimmi salt pans](data/parks/nature_areas.geojson) | Ερημίτης και Αλυκές Λευκίμμης | OpenStreetMap | ⚠️ |
| [Parks and gardens](data/parks/parks_and_gardens.geojson) | Πάρκα και κήποι | OpenStreetMap | ⚠️ |
| [Playgrounds](data/parks/playgrounds.geojson) | Παιδικές χαρές | OpenStreetMap | ⚠️ |
| [Sports pitches](data/parks/sports_pitches.geojson) | Γήπεδα | OpenStreetMap | ⚠️ |
| [Town squares](data/parks/town_squares.geojson) | Πλατείες | OpenStreetMap | ⚠️ |
| [Wildlife refuges](data/parks/wildlife_refuges.geojson) | Καταφύγια άγριας ζωής | Municipality of Corfu | ⚠️ |

</details>

<details>
<summary><b>poi</b> · Points of interest (8)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Bay and gulf names](data/poi/bay_names.geojson) | Ονόματα όρμων και κόλπων | Own work | ✅ |
| [Capes](data/poi/capes.geojson) | Ακρωτήρια | OpenStreetMap | ⚠️ |
| [Churches](data/poi/churches.geojson) | Ναοί | OpenStreetMap | ⚠️ |
| [Citizen service centres (KEP)](data/poi/citizen_service_centres.geojson) | ΚΕΠ | Municipality of Corfu | ⚠️ |
| [Elderly care centres](data/poi/elderly_care_centres.geojson) | Κέντρα φροντίδας ηλικιωμένων | Municipality of Corfu | ⚠️ |
| [Listed monuments](data/poi/listed_monuments.geojson) | Κηρυγμένα μνημεία | Municipality of Corfu | ➖ |
| [Schools](data/poi/schools.geojson) | Σχολεία | Municipality of Corfu | ⚠️ |
| [Town square names](data/poi/town_square_names.geojson) | Ονόματα πλατειών | Own work | ✅ |

</details>

<details>
<summary><b>roads</b> · Roads (13)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Agios Prokopios roads](data/roads/agios_prokopios_roads.geojson) | Δρόμοι Αγίου Προκοπίου | OpenStreetMap | ⚠️ |
| [Corfu port roads](data/roads/corfu_port_roads.geojson) | Δρόμοι λιμανιού Κέρκυρας | OpenStreetMap | ⚠️ |
| [General Hospital roads](data/roads/hospital_roads.geojson) | Δρόμοι Γενικού Νοσοκομείου | OpenStreetMap | ⚠️ |
| [Map corrections: central villages](data/roads/map_corrections_central_villages.geojson) | Διορθώσεις χάρτη: χωριά Μέσης | Own work | ✅ |
| [Map corrections: Corfu town](data/roads/map_corrections_corfu_town.geojson) | Διορθώσεις χάρτη: πόλη Κέρκυρας | Own work | ✅ |
| [Map corrections: hospital](data/roads/map_corrections_hospital.geojson) | Διορθώσεις χάρτη: νοσοκομείο | Own work | ✅ |
| [Map corrections: port](data/roads/map_corrections_port.geojson) | Διορθώσεις χάρτη: λιμάνι | Own work | ✅ |
| [Corfu Motocross Park roads](data/roads/motocross_park_roads.geojson) | Δρόμοι πάρκου Motocross | OpenStreetMap | ⚠️ |
| [National roads EO24, EO25 and the road to Lefkimmi (EO23)](data/roads/national_roads.geojson) | Εθνικές οδοί ΕΟ24, ΕΟ25 και ο δρόμος Λευκίμμης (ΕΟ23) | OpenStreetMap | ⚠️ |
| [National Stadium roads](data/roads/national_stadium_roads.geojson) | Δρόμοι Εθνικού Σταδίου | OpenStreetMap | ⚠️ |
| [Provincial roads 2201-2232](data/roads/provincial_roads.geojson) | Επαρχιακές οδοί 2201-2232 | OpenStreetMap | ⚠️ |
| [Solari roads (EO24)](data/roads/solari_roads.geojson) | Δρόμοι Σολάρι (ΕΟ24) | OpenStreetMap | ⚠️ |
| [Traffic Training Park roads](data/roads/traffic_training_park_roads.geojson) | Δρόμοι Πάρκου Κυκλοφοριακής Αγωγής | OpenStreetMap | ⚠️ |

</details>

<details>
<summary><b>trails</b> · Trails and pedestrian paths (33)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Achilleion Palace paths](data/trails/achilleion_paths.geojson) | Μονοπάτια Αχιλλείου | OpenStreetMap | ⚠️ |
| [Agios Prokopios paths](data/trails/agios_prokopios_paths.geojson) | Μονοπάτια Αγίου Προκοπίου | OpenStreetMap | ⚠️ |
| [Agios Prokopios square paths](data/trails/agios_prokopios_square_paths.geojson) | Διαδρομές πλατείας Αγίου Προκοπίου | OpenStreetMap | ⚠️ |
| [Angelokastro paths](data/trails/angelokastro_paths.geojson) | Μονοπάτια Αγγελόκαστρου | OpenStreetMap | ⚠️ |
| [Aqualand paths](data/trails/aqualand_paths.geojson) | Διαδρομές Aqualand | OpenStreetMap | ⚠️ |
| [Walkways of Corfu town and villages (March 2023)](data/trails/corfu_town_walkways.geojson) | Πεζόδρομοι πόλης και χωριών (Μάρτιος 2023) | OpenStreetMap | ⚠️ |
| [Erimitis trails](data/trails/erimitis_trails.geojson) | Μονοπάτια Ερημίτη | OpenStreetMap | ⚠️ |
| [Garitsa and Anemomylos paths](data/trails/garitsa_paths.geojson) | Διαδρομές Γαρίτσας και Ανεμόμυλου | OpenStreetMap | ⚠️ |
| [Gastouri trails](data/trails/gastouri_trails.geojson) | Μονοπάτια Γαστουρίου | OpenStreetMap | ⚠️ |
| [Gides trail](data/trails/gides_trail.geojson) | Μονοπάτι Γίδες | OpenStreetMap | ⚠️ |
| [Gouvia Marina paths](data/trails/gouvia_marina_paths.geojson) | Διαδρομές μαρίνας Γουβιών | OpenStreetMap | ⚠️ |
| [Kapodistrias Museum paths](data/trails/kapodistrias_museum_paths.geojson) | Διαδρομές Μουσείου Καποδίστρια | OpenStreetMap | ⚠️ |
| [Kassiopi Fortress paths](data/trails/kassiopi_fortress_paths.geojson) | Μονοπάτια Φρουρίου Κασσιόπης | OpenStreetMap | ⚠️ |
| [Kastellanoi Mesis paths](data/trails/kastellanoi_mesis_paths.geojson) | Διαδρομές Καστελλάνων Μέσης | OpenStreetMap | ⚠️ |
| [Korission Lagoon paths](data/trails/korission_lagoon_paths.geojson) | Μονοπάτια λιμνοθάλασσας Κορισσίων | OpenStreetMap | ⚠️ |
| [Kynopiastes paths](data/trails/kynopiastes_paths.geojson) | Διαδρομές Κυνοπιαστών | OpenStreetMap | ⚠️ |
| [Magoulades trails](data/trails/magoulades_trails.geojson) | Μονοπάτια Μαγουλάδων | OpenStreetMap | ⚠️ |
| [Mantouki square paths](data/trails/mantouki_square_paths.geojson) | Διαδρομές πλατείας Μαντουκίου | OpenStreetMap | ⚠️ |
| [Mon Repos paths](data/trails/mon_repos_paths.geojson) | Μονοπάτια Μον Ρεπό | OpenStreetMap | ⚠️ |
| [Museum of Asian Art paths](data/trails/museum_of_asian_art_paths.geojson) | Διαδρομές Μουσείου Ασιατικής Τέχνης | OpenStreetMap | ⚠️ |
| [Paths above NAOK](data/trails/naok_paths.geojson) | Διαδρομές πάνω από τον ΝΑΟΚ | OpenStreetMap | ⚠️ |
| [New Fortress paths](data/trails/new_fortress_paths.geojson) | Διαδρομές Νέου Φρουρίου | OpenStreetMap | ⚠️ |
| [Old Fortress paths](data/trails/old_fortress_paths.geojson) | Διαδρομές Παλαιού Φρουρίου | OpenStreetMap | ⚠️ |
| [Old Town pedestrian streets](data/trails/old_town_pedestrian_streets.geojson) | Πεζόδρομοι Παλαιάς Πόλης | Own work | ✅ |
| [Pontikonisi paths](data/trails/pontikonisi_paths.geojson) | Μονοπάτια Ποντικονησίου | OpenStreetMap | ⚠️ |
| [Psychiatreiou Square path](data/trails/psychiatreiou_square_path.geojson) | Διαδρομή πλατείας Ψυχιατρείου | OpenStreetMap | ⚠️ |
| [San Rocco (Saroko) Square paths](data/trails/san_rocco_square_paths.geojson) | Διαδρομές πλατείας Σαρόκο | OpenStreetMap | ⚠️ |
| [Sinarades trails](data/trails/sinarades_trails.geojson) | Μονοπάτια Σιναράδων | OpenStreetMap | ⚠️ |
| [Spianada paths](data/trails/spianada_paths.geojson) | Διαδρομές Σπιανάδας | OpenStreetMap | ⚠️ |
| [Town Hall Square paths](data/trails/town_hall_square_paths.geojson) | Διαδρομές πλατείας Δημαρχείου | OpenStreetMap | ⚠️ |
| [Union Park paths](data/trails/union_park_paths.geojson) | Διαδρομές Πάρκου Ενώσεως | OpenStreetMap | ⚠️ |
| [Vido island trails](data/trails/vido_island_trails.geojson) | Μονοπάτια νησίδας Βίδο | OpenStreetMap | ⚠️ |
| [Waymarked trails of central Corfu](data/trails/waymarked_trails_central_corfu.geojson) | Σηματοδοτημένα μονοπάτια Μέσης Κέρκυρας | Unknown | ⚠️ |

</details>

<details>
<summary><b>transit</b> · Transit station footprints (5)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [City bus stops](data/transit/city_bus_stops.csv) | Στάσεις Αστικού ΚΤΕΛ | Bus operator | ➖ |
| [Intercity bus lines](data/transit/intercity_bus_lines.json) | Γραμμές Υπεραστικού ΚΤΕΛ | Bus operator | ➖ |
| [Intercity bus station platforms](data/transit/intercity_bus_platforms.geojson) | Αποβάθρες Υπεραστικού ΚΤΕΛ | OpenStreetMap | ➖ |
| [Intercity bus station](data/transit/intercity_bus_station.geojson) | Σταθμός Υπεραστικού ΚΤΕΛ | Own work | ✅ |
| [Intercity bus stops](data/transit/intercity_bus_stops.csv) | Στάσεις Υπεραστικού ΚΤΕΛ | Bus operator | ➖ |

</details>

<details>
<summary><b>water</b> · Water bodies (6)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Aqualand pools and slides](data/water/aqualand_pools.geojson) | Πισίνες και τσουλήθρες Aqualand | OpenStreetMap | ⚠️ |
| [Bays and straits](data/water/bays_and_straits.geojson) | Όρμοι και στενά | Own work | ✅ |
| [Lagoons](data/water/lagoons.geojson) | Λιμνοθάλασσες | OpenStreetMap | ⚠️ |
| [Ponds and fountains](data/water/ponds_and_fountains.geojson) | Λίμνες και συντριβάνια | OpenStreetMap | ⚠️ |
| [Ports and marinas](data/water/ports_and_marinas.geojson) | Λιμάνια και μαρίνες | OpenStreetMap | ⚠️ |
| [Rivers and canals](data/water/rivers_and_canals.geojson) | Ποτάμια και κανάλια | OpenStreetMap | ⚠️ |

</details>

<details>
<summary><b>other</b> · Not accepted by Google (18)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Antennas](data/other/antennas.geojson) | Κεραίες | Municipality of Corfu | ➖ |
| [Archaeological sites](data/other/archaeological_sites.geojson) | Αρχαιολογικοί χώροι | Municipality of Corfu | ➖ |
| [City wall lines](data/other/city_wall_lines.geojson) | Γραμμές τειχών | OpenStreetMap | ➖ |
| [Contour lines 25 m](data/other/contours_25m.kmz) | Ισοϋψείς 25 μ. | Municipality of Corfu | ➖ |
| [Contour lines 5 m](data/other/contours_5m.kmz) | Ισοϋψείς 5 μ. | Municipality of Corfu | ➖ |
| [Forest map 2021 (draft)](data/other/forest_map_2021.kmz) | Δασικός χάρτης 2021 (προσχέδιο) | Municipality of Corfu | ➖ |
| [Hillshade (link to the municipal map server)](data/other/hillshade_link.kml) | Σκίαση αναγλύφου (σύνδεσμος) | Municipality of Corfu | ➖ |
| [General Hospital indoor rooms](data/other/hospital_indoor_rooms.geojson) | Εσωτερικοί χώροι Γενικού Νοσοκομείου | OpenStreetMap | ➖ |
| [Orthophoto tile index 1:5000](data/other/orthophoto_tile_index.geojson) | Ευρετήριο ορθοφωτοχαρτών 1:5000 | Municipality of Corfu | ➖ |
| [Outdoor advertising spots](data/other/outdoor_advertising.geojson) | Υπαίθριες διαφημίσεις | Municipality of Corfu | ➖ |
| [Place names (ELSTAT)](data/other/place_names_elstat.geojson) | Τοπωνύμια ΕΛΣΤΑΤ | Municipality of Corfu | ➖ |
| [Junctions of the national roads](data/other/road_junctions.geojson) | Κόμβοι εθνικών οδών | OpenStreetMap | ➖ |
| [Roof parts and columns of landmarks](data/other/roof_and_column_details.geojson) | Στέγες και κίονες μνημείων | OpenStreetMap | ➖ |
| [Entrances of fortresses and Achilleion](data/other/site_entrances.geojson) | Είσοδοι φρουρίων και Αχιλλείου | Own work | ➖ |
| [Street lights](data/other/street_lights.geojson) | Φωτιστικά δρόμων | Municipality of Corfu | ➖ |
| [Underground bins](data/other/underground_bins.geojson) | Υπόγειοι κάδοι | Municipality of Corfu | ➖ |
| [Water abstraction points](data/other/water_abstraction_points.geojson) | Σημεία υδροληψίας | Municipality of Corfu | ➖ |
| [Start and end points of the waymarked trails](data/other/waymarked_trail_points.geojson) | Σημεία αρχής και τέλους σηματοδοτημένων μονοπατιών | Unknown | ➖ |

</details>

<details>
<summary><b>other_places</b> · Outside Corfu (4)</summary>

| Dataset | Τίτλος | Source | Google |
| :--- | :--- | :--- | :---: |
| [Lycabettus funicular line, Athens](other_places/athens/other/lycabettus_funicular_line.geojson) | Γραμμή τελεφερίκ Λυκαβηττού, Αθήνα | OpenStreetMap | ➖ |
| [Lycabettus funicular stations, Athens](other_places/athens/transit/lycabettus_funicular_stations.geojson) | Σταθμοί τελεφερίκ Λυκαβηττού, Αθήνα | OpenStreetMap | ⚠️ |
| [Municipal district borders 2009, Greece](other_places/greece/boundaries/municipal_district_borders_2009.shp) | Όρια δημοτικών διαμερισμάτων 2009, Ελλάδα | Unknown | ➖ |
| [Public Wi-Fi spots, Greece](other_places/greece/other/public_wifi.geojson) | Δημόσια Wi-Fi, Ελλάδα | Unknown | ➖ |

</details>

<!-- datasets:end -->

---

## 🔁 How a layer reaches Google

```mermaid
flowchart TD
    osm["OpenStreetMap<br>export"] --> convert
    maps["Own drawing<br>in My Maps"] --> convert
    town["Municipal<br>layer"] --> convert

    convert["<b>convert.py</b><br>renames the fields"] --> data[("data/")]
    data --> check{"<b>check.py</b>"}
    check -- "problem" --> fix["You fix<br>the layer"]
    fix --> data
    check -- "clean" --> export["<b>export.py</b><br>builds the packages"]
    export --> upload["google_ready/<br>upload"]
    export --> rights["google_ready/<br>check_rights_first"]
    upload --> google(["Google Maps Content Partners"])
    rights -. "only with permission" .-> google

    classDef tool fill:#dcfce7,stroke:#16a34a,color:#052e16
    classDef store fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef plain fill:#f1f5f9,stroke:#94a3b8,color:#0f172a
    classDef stop fill:#fef3c7,stroke:#d97706,color:#451a03
    class convert,check,export tool
    class data,upload,google store
    class osm,maps,town,fix plain
    class rights stop
```

Build all packages with Docker:

```shell
docker compose run --rm gis
```

Or with Python 3.12:

```shell
pip install -r requirements.txt
python scripts/check.py
python scripts/export.py
```

Each layer becomes a Shapefile ZIP and a KML file in `google_ready/`. The steps for an upload are in [docs/google_upload.md](docs/google_upload.md).

---

## ✅ Automatic checks

GitHub runs [check.yml](.github/workflows/check.yml) on every push and pull request. It stops when it finds one of these problems:

- a file name with spaces, capital letters, or Greek letters
- a file that does not open, or a Shapefile with a missing part
- a layer with a broken shape, a repeated ID, or a point outside Corfu
- a layer without a field that Google needs, or with a value that Google does not accept
- a layer that is missing from the catalog
- a file larger than 100 MB, which GitHub refuses

The run also keeps the Google packages for 30 days. Open the run on the **Actions** tab to download them.

---

## 🗺️ Formats and coordinates

- **GeoJSON** for the layers, because GitHub draws it and QGIS reads it.
- **KMZ** for the three layers that are too large for GeoJSON: the contour lines and the forest map.
- **CSV and JSON** for the bus stops and bus lines.

All of `data/` uses **WGS 84** (`EPSG:4326`). The district borders in `other_places/greece/` use the **Greek Grid** (`EPSG:2100`), and so do a few coordinate columns of the municipal layers.

---

## 🤝 Contributing

To report a mistake, open an [issue](../../issues). To add or correct a layer:

1. Export the layer as CSV, KML, or GeoJSON. Do not use Excel. It cuts long shapes at 32,767 characters.
2. Convert it. The folder name sets the data type:
   ```shell
   python scripts/convert.py export.kml data/trails/my_new_paths.geojson
   ```
3. Add a row for the layer to [data/catalog.csv](data/catalog.csv) with its source and licence.
4. Refresh the tables and check the result:
   ```shell
   python scripts/catalog.py
   python scripts/check.py
   ```
5. Open a pull request.

With Docker, put `docker compose run --rm gis` in front of each `python` command.

---

## 📄 Licence

The licence depends on where a layer comes from. The `licence` column of [catalog.csv](data/catalog.csv) gives it for each layer, and [docs/data_sources.md](docs/data_sources.md) lists the credits.

- **OpenStreetMap layers.** Contains data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). You must give credit and share changes under the same licence.
- **Municipal layers.** Published by the Municipality of Corfu on [OpenDataCorfu.gr](https://opendatacorfu.gr), most of them under CC BY.
- **Own work and scripts.** [CC0 1.0](LICENSE).
