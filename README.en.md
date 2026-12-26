<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Ελληνικά-lightgrey?style=for-the-badge" alt="Ελληνικά"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/English-0D5EAF?style=for-the-badge" alt="English"></a>
</p>

<img src="https://static.vecteezy.com/system/resources/previews/030/933/668/non_2x/doodle-freehand-drawing-of-corfu-island-map-free-png.png" alt="Outline of Corfu" width="40px" align="right">

# Corfu geospatial data

[![Check data](https://github.com/georgekrds/Corfu-GIS-Data/actions/workflows/check.yml/badge.svg)](https://github.com/georgekrds/Corfu-GIS-Data/actions/workflows/check.yml)
[![GeoJSON](https://img.shields.io/badge/GeoJSON-F7DF1E?style=flat&logo=json&logoColor=black)](data/)
[![Shapefile, KMZ](https://img.shields.io/badge/Shapefile%20%7C%20KMZ-2563EB?style=flat)](packages/)
[![QGIS, Python](https://img.shields.io/badge/QGIS%20%7C%20Python-589632?style=flat&logo=qgis&logoColor=white)](scripts/)

An open collection of map layers for the island of **Corfu (Kerkyra), Greece**: roads, trails, buildings, water, parks, buses, charging stations for electric vehicles, and the open data of the municipality.

![Five maps that alternate: the island, the town, the bus stops, the geology, and the Easter road closures.](docs/images/en/slideshow.gif)

<details>
<summary>See the pictures one by one</summary>

![The whole island with national and provincial roads, trails, and contour lines.](docs/images/en/island.png)

![Corfu town with buildings, pedestrian streets, city walls, and parks.](docs/images/en/town.png)

![The stops of the city and the intercity buses.](docs/images/en/buses.png)

![The rocks and the faults of the island.](docs/images/en/geology.png)

![The town streets that close at Easter, with the hours.](docs/images/en/easter.png)

</details>

> [!IMPORTANT]
> The layers are for information, research, and education. Check the accuracy of a layer before you use it in an engineering or navigation project.

---

## 👀 Look at the data

Almost every layer exists in two copies:

| Copy | Format | Use it to |
| :--- | :--- | :--- |
| [data/](data/) and [closures/](closures/) | GeoJSON | See the map here. Open a `.geojson` file and GitHub draws it. |
| [packages/ready/](packages/ready/) | Shapefile and KMZ, and GeoJSON for the road closures | Upload or open the layer in another program. The fields are checked, and the licence also allows commercial use, under [its terms](#-licence). |
| [packages/reference/](packages/reference/) | Shapefile, and GeoJSON for the road closures | Get the other layers. Their licence has limits or is not clear, they have no standard fields, they change every day, or they are for a past year. |

GitHub does not draw maps over 10 MB. For this reason, a large layer is a folder with parts from north to south: `part_1.geojson`, `part_2.geojson`, and so on. In `packages/` the same layer is one file.

---

## 📂 Structure

```mermaid
flowchart LR
    src(["Municipality, registers,<br>own work"]) -->|"fetch.py, convert.py"| data["<b>data/</b><br>GeoJSON for GitHub"]
    data -->|"check.py"| ok{"Correct?"}
    ok -->|"export.py"| ready["<b>packages/ready/</b><br>to upload"]
    ok -->|"export.py"| ref["<b>packages/reference/</b><br>for reference"]

    classDef main fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef leaf fill:#f1f5f9,stroke:#94a3b8,color:#0f172a
    class data main
    class ready,ref,ok,src leaf
```

| Folder | What it holds |
| :--- | :--- |
| [data/](data/) | The layers, one folder for each type. [catalog.csv](data/catalog.csv) gives the source and the licence of each one. |
| [data/municipal/](data/municipal/) | Open data of the municipality: fire hydrants, geological and forest maps, monuments, emissions, and more |
| [closures/](closures/) | [Easter road closures](#-easter-road-closures), one folder for 2024 and for each year from 2026 to 2037 |
| [packages/](packages/) | The second copy, for other programs |
| [other_places/](other_places/) | Layers outside Corfu |
| [models/old_fortress/](models/old_fortress/) | 3D model of the Old Fortress from drone photos |
| [docs/](docs/) | [Sources and licences](docs/data_sources.md), a [reference map of the island](docs/maps/orientation_map_2016.pdf), and [road signs](docs/road_signs/) |
| [scripts/](scripts/) | The programs described below |

---

## 🧭 Layers

<!-- datasets:start -->

<details>
<summary><b>addresses</b> · Address points (1)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [House numbers](data/addresses/house_numbers.geojson) | [Shapefile](packages/reference/addresses/house_numbers.zip) | Municipality of Corfu |

</details>

<details>
<summary><b>bicycle</b> · Bicycle facilities (2)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Corfu town cycleways](data/bicycle/corfu_town_cycleways.geojson) | [Shapefile](packages/ready/bicycle/corfu_town_cycleways.zip) · [KMZ](packages/ready/bicycle/corfu_town_cycleways.kmz) | Own work |
| [Old Port shared paths](data/bicycle/old_port_shared_paths.geojson) | [Shapefile](packages/ready/bicycle/old_port_shared_paths.zip) · [KMZ](packages/ready/bicycle/old_port_shared_paths.kmz) | Own work |

</details>

<details>
<summary><b>boundaries</b> · Political and postal boundaries (3)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Localities and suburbs](data/boundaries/localities.geojson) | [Shapefile](packages/reference/boundaries/localities.zip) | Own work |
| [Municipal communities (Kallikratis)](data/boundaries/municipal_communities.geojson) | [Shapefile](packages/reference/boundaries/municipal_communities.zip) | Municipality of Corfu |
| [Postal codes](data/boundaries/postal_codes.geojson) | [Shapefile](packages/reference/boundaries/postal_codes.zip) | Municipality of Corfu |

</details>

<details>
<summary><b>buildings</b> · Building footprints (11)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Airport buildings](data/buildings/airport_buildings.geojson) | [Shapefile](packages/ready/buildings/airport_buildings.zip) · [KMZ](packages/ready/buildings/airport_buildings.kmz) | Own work |
| [Aqualand buildings](data/buildings/aqualand_buildings.geojson) | [Shapefile](packages/ready/buildings/aqualand_buildings.zip) · [KMZ](packages/ready/buildings/aqualand_buildings.kmz) | Own work |
| [Corfu port buildings](data/buildings/corfu_port_buildings.geojson) | [Shapefile](packages/ready/buildings/corfu_port_buildings.zip) · [KMZ](packages/ready/buildings/corfu_port_buildings.kmz) | Own work |
| [Corfu town buildings](data/buildings/corfu_town_buildings.geojson) | [Shapefile](packages/ready/buildings/corfu_town_buildings.zip) · [KMZ](packages/ready/buildings/corfu_town_buildings.kmz) | Own work |
| [General Hospital buildings](data/buildings/hospital_buildings.geojson) | [Shapefile](packages/ready/buildings/hospital_buildings.zip) · [KMZ](packages/ready/buildings/hospital_buildings.kmz) | Own work |
| [Landmark buildings of Corfu town](data/buildings/landmark_buildings.geojson) | [Shapefile](packages/ready/buildings/landmark_buildings.zip) · [KMZ](packages/ready/buildings/landmark_buildings.kmz) | Own work |
| [Mon Repos buildings](data/buildings/mon_repos_buildings.geojson) | [Shapefile](packages/ready/buildings/mon_repos_buildings.zip) · [KMZ](packages/ready/buildings/mon_repos_buildings.kmz) | Own work |
| [National Stadium buildings](data/buildings/national_stadium_buildings.geojson) | [Shapefile](packages/ready/buildings/national_stadium_buildings.zip) · [KMZ](packages/ready/buildings/national_stadium_buildings.kmz) | Own work |
| [Old city walls](data/buildings/old_city_walls.geojson) | [Shapefile](packages/ready/buildings/old_city_walls.zip) · [KMZ](packages/ready/buildings/old_city_walls.kmz) | Own work |
| [Old Fortress buildings](data/buildings/old_fortress_buildings.geojson) | [Shapefile](packages/ready/buildings/old_fortress_buildings.zip) · [KMZ](packages/ready/buildings/old_fortress_buildings.kmz) | Own work |
| [Spianada buildings and monuments](data/buildings/spianada_buildings.geojson) | [Shapefile](packages/ready/buildings/spianada_buildings.zip) · [KMZ](packages/ready/buildings/spianada_buildings.kmz) | Own work |

</details>

<details>
<summary><b>charging</b> · Public charging stations for electric vehicles (1)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Public charging stations](data/charging/public_chargers.geojson) | [Shapefile](packages/reference/charging/public_chargers.zip) | Ministry of Infrastructure and Transport |

</details>

<details>
<summary><b>closures</b> · Road closures (27)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Holy Week 2024, 1-4 May](closures/2024/holy_week_2024.geojson) | [GeoJSON](packages/reference/closures/2024/holy_week_2024.geojson) | Own work |
| [Palm Sunday 2024, 28 April](closures/2024/palm_sunday_2024.geojson) | [GeoJSON](packages/reference/closures/2024/palm_sunday_2024.geojson) | Own work |
| [Holy Week 2026, 9-11 April](closures/2026/holy_week_2026.geojson) | [GeoJSON](packages/reference/closures/2026/holy_week_2026.geojson) | Own work |
| [Palm Sunday 2026, 5 April](closures/2026/palm_sunday_2026.geojson) | [GeoJSON](packages/reference/closures/2026/palm_sunday_2026.geojson) | Own work |
| [Holy Week 2027, 29 April - 1 May](closures/2027/holy_week_2027.geojson) | [GeoJSON](packages/ready/closures/2027/holy_week_2027.geojson) | Own work |
| [Palm Sunday 2027, 25 April](closures/2027/palm_sunday_2027.geojson) | [GeoJSON](packages/ready/closures/2027/palm_sunday_2027.geojson) | Own work |
| [Holy Week 2028, 13-15 April](closures/2028/holy_week_2028.geojson) | [GeoJSON](packages/ready/closures/2028/holy_week_2028.geojson) | Own work |
| [Palm Sunday 2028, 9 April](closures/2028/palm_sunday_2028.geojson) | [GeoJSON](packages/ready/closures/2028/palm_sunday_2028.geojson) | Own work |
| [Holy Week 2029, 5-7 April](closures/2029/holy_week_2029.geojson) | [GeoJSON](packages/ready/closures/2029/holy_week_2029.geojson) | Own work |
| [Palm Sunday 2029, 1 April](closures/2029/palm_sunday_2029.geojson) | [GeoJSON](packages/ready/closures/2029/palm_sunday_2029.geojson) | Own work |
| [Holy Week 2030, 25-27 April](closures/2030/holy_week_2030.geojson) | [GeoJSON](packages/ready/closures/2030/holy_week_2030.geojson) | Own work |
| [Palm Sunday 2030, 21 April](closures/2030/palm_sunday_2030.geojson) | [GeoJSON](packages/ready/closures/2030/palm_sunday_2030.geojson) | Own work |
| [Holy Week 2031, 10-12 April](closures/2031/holy_week_2031.geojson) | [GeoJSON](packages/ready/closures/2031/holy_week_2031.geojson) | Own work |
| [Palm Sunday 2031, 6 April](closures/2031/palm_sunday_2031.geojson) | [GeoJSON](packages/ready/closures/2031/palm_sunday_2031.geojson) | Own work |
| [Holy Week 2032, 29 April - 1 May](closures/2032/holy_week_2032.geojson) | [GeoJSON](packages/ready/closures/2032/holy_week_2032.geojson) | Own work |
| [Palm Sunday 2032, 25 April](closures/2032/palm_sunday_2032.geojson) | [GeoJSON](packages/ready/closures/2032/palm_sunday_2032.geojson) | Own work |
| [Holy Week 2033, 21-23 April](closures/2033/holy_week_2033.geojson) | [GeoJSON](packages/ready/closures/2033/holy_week_2033.geojson) | Own work |
| [Palm Sunday 2033, 17 April](closures/2033/palm_sunday_2033.geojson) | [GeoJSON](packages/ready/closures/2033/palm_sunday_2033.geojson) | Own work |
| [Holy Week 2034, 6-8 April](closures/2034/holy_week_2034.geojson) | [GeoJSON](packages/ready/closures/2034/holy_week_2034.geojson) | Own work |
| [Palm Sunday 2034, 2 April](closures/2034/palm_sunday_2034.geojson) | [GeoJSON](packages/ready/closures/2034/palm_sunday_2034.geojson) | Own work |
| [Holy Week 2035, 26-28 April](closures/2035/holy_week_2035.geojson) | [GeoJSON](packages/ready/closures/2035/holy_week_2035.geojson) | Own work |
| [Palm Sunday 2035, 22 April](closures/2035/palm_sunday_2035.geojson) | [GeoJSON](packages/ready/closures/2035/palm_sunday_2035.geojson) | Own work |
| [Holy Week 2036, 17-19 April](closures/2036/holy_week_2036.geojson) | [GeoJSON](packages/ready/closures/2036/holy_week_2036.geojson) | Own work |
| [Palm Sunday 2036, 13 April](closures/2036/palm_sunday_2036.geojson) | [GeoJSON](packages/ready/closures/2036/palm_sunday_2036.geojson) | Own work |
| [Holy Week 2037, 2-4 April](closures/2037/holy_week_2037.geojson) | [GeoJSON](packages/ready/closures/2037/holy_week_2037.geojson) | Own work |
| [Palm Sunday 2037, 29 March](closures/2037/palm_sunday_2037.geojson) | [GeoJSON](packages/ready/closures/2037/palm_sunday_2037.geojson) | Own work |
| [Streets that close at Easter](closures/streets.geojson) |  | Own work |

</details>

<details>
<summary><b>parcels</b> · Land parcels (1)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Land parcels of the cadastre](data/parcels/land_parcels) | [Shapefile](packages/reference/parcels/land_parcels.zip) | Municipality of Corfu |

</details>

<details>
<summary><b>parking</b> · Parking features (2)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [General Hospital parking](data/parking/hospital_parking.geojson) | [Shapefile](packages/ready/parking/hospital_parking.zip) · [KMZ](packages/ready/parking/hospital_parking.kmz) | Own work |
| [Parking areas](data/parking/parking_areas.geojson) | [Shapefile](packages/ready/parking/parking_areas.zip) · [KMZ](packages/ready/parking/parking_areas.kmz) | Own work |

</details>

<details>
<summary><b>parks</b> · Parks and protected areas (11)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Beaches](data/parks/beaches.geojson) | [Shapefile](packages/ready/parks/beaches.zip) · [KMZ](packages/ready/parks/beaches.kmz) | Own work |
| [Cemeteries](data/parks/cemeteries.geojson) | [Shapefile](packages/ready/parks/cemeteries.zip) · [KMZ](packages/ready/parks/cemeteries.kmz) | Own work |
| [Fortresses](data/parks/fortresses.geojson) | [Shapefile](packages/ready/parks/fortresses.zip) · [KMZ](packages/ready/parks/fortresses.kmz) | Own work |
| [Grass and woodland](data/parks/green_spaces.geojson) | [Shapefile](packages/reference/parks/green_spaces.zip) | Own work |
| [Natura 2000 sites](data/parks/natura_2000_sites.geojson) | [Shapefile](packages/ready/parks/natura_2000_sites.zip) · [KMZ](packages/ready/parks/natura_2000_sites.kmz) | Municipality of Corfu |
| [Erimitis and Lefkimmi salt pans](data/parks/nature_areas.geojson) | [Shapefile](packages/ready/parks/nature_areas.zip) · [KMZ](packages/ready/parks/nature_areas.kmz) | Own work |
| [Parks and gardens](data/parks/parks_and_gardens.geojson) | [Shapefile](packages/ready/parks/parks_and_gardens.zip) · [KMZ](packages/ready/parks/parks_and_gardens.kmz) | Own work |
| [Playgrounds](data/parks/playgrounds.geojson) | [Shapefile](packages/ready/parks/playgrounds.zip) · [KMZ](packages/ready/parks/playgrounds.kmz) | Own work |
| [Sports pitches](data/parks/sports_pitches.geojson) | [Shapefile](packages/ready/parks/sports_pitches.zip) · [KMZ](packages/ready/parks/sports_pitches.kmz) | Own work |
| [Town squares](data/parks/town_squares.geojson) | [Shapefile](packages/ready/parks/town_squares.zip) · [KMZ](packages/ready/parks/town_squares.kmz) | Own work |
| [Wildlife refuges](data/parks/wildlife_refuges.geojson) | [Shapefile](packages/ready/parks/wildlife_refuges.zip) · [KMZ](packages/ready/parks/wildlife_refuges.kmz) | Municipality of Corfu |

</details>

<details>
<summary><b>poi</b> · Points of interest (9)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Bay and gulf names](data/poi/bay_names.geojson) | [Shapefile](packages/ready/poi/bay_names.zip) · [KMZ](packages/ready/poi/bay_names.kmz) | Own work |
| [Capes](data/poi/capes.geojson) | [Shapefile](packages/ready/poi/capes.zip) · [KMZ](packages/ready/poi/capes.kmz) | Own work |
| [Churches](data/poi/churches.geojson) | [Shapefile](packages/ready/poi/churches.zip) · [KMZ](packages/ready/poi/churches.kmz) | Own work |
| [Citizen service centres (KEP)](data/poi/citizen_service_centres.geojson) | [Shapefile](packages/ready/poi/citizen_service_centres.zip) · [KMZ](packages/ready/poi/citizen_service_centres.kmz) | Municipality of Corfu |
| [Elderly care centres](data/poi/elderly_care_centres.geojson) | [Shapefile](packages/ready/poi/elderly_care_centres.zip) · [KMZ](packages/ready/poi/elderly_care_centres.kmz) | Municipality of Corfu |
| [Listed monuments](data/poi/listed_monuments.geojson) | [Shapefile](packages/reference/poi/listed_monuments.zip) | Municipality of Corfu |
| [Nursery schools](data/poi/nurseries.geojson) | [Shapefile](packages/ready/poi/nurseries.zip) · [KMZ](packages/ready/poi/nurseries.kmz) | Municipality of Corfu |
| [Schools and education offices](data/poi/schools.geojson) | [Shapefile](packages/ready/poi/schools.zip) · [KMZ](packages/ready/poi/schools.kmz) | Municipality of Corfu |
| [Town square names](data/poi/town_square_names.geojson) | [Shapefile](packages/ready/poi/town_square_names.zip) · [KMZ](packages/ready/poi/town_square_names.kmz) | Own work |

</details>

<details>
<summary><b>roads</b> · Roads (13)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Agios Prokopios roads](data/roads/agios_prokopios_roads.geojson) | [Shapefile](packages/ready/roads/agios_prokopios_roads.zip) · [KMZ](packages/ready/roads/agios_prokopios_roads.kmz) | Own work |
| [Corfu port roads](data/roads/corfu_port_roads.geojson) | [Shapefile](packages/ready/roads/corfu_port_roads.zip) · [KMZ](packages/ready/roads/corfu_port_roads.kmz) | Own work |
| [General Hospital roads](data/roads/hospital_roads.geojson) | [Shapefile](packages/ready/roads/hospital_roads.zip) · [KMZ](packages/ready/roads/hospital_roads.kmz) | Own work |
| [Map corrections: central villages](data/roads/map_corrections_central_villages.geojson) | [Shapefile](packages/ready/roads/map_corrections_central_villages.zip) · [KMZ](packages/ready/roads/map_corrections_central_villages.kmz) | Own work |
| [Map corrections: Corfu town](data/roads/map_corrections_corfu_town.geojson) | [Shapefile](packages/ready/roads/map_corrections_corfu_town.zip) · [KMZ](packages/ready/roads/map_corrections_corfu_town.kmz) | Own work |
| [Map corrections: hospital](data/roads/map_corrections_hospital.geojson) | [Shapefile](packages/ready/roads/map_corrections_hospital.zip) · [KMZ](packages/ready/roads/map_corrections_hospital.kmz) | Own work |
| [Map corrections: port](data/roads/map_corrections_port.geojson) | [Shapefile](packages/ready/roads/map_corrections_port.zip) · [KMZ](packages/ready/roads/map_corrections_port.kmz) | Own work |
| [Corfu Motocross Park roads](data/roads/motocross_park_roads.geojson) | [Shapefile](packages/ready/roads/motocross_park_roads.zip) · [KMZ](packages/ready/roads/motocross_park_roads.kmz) | Own work |
| [National roads EO24, EO25 and the road to Lefkimmi (EO23)](data/roads/national_roads.geojson) | [Shapefile](packages/ready/roads/national_roads.zip) · [KMZ](packages/ready/roads/national_roads.kmz) | Own work |
| [National Stadium roads](data/roads/national_stadium_roads.geojson) | [Shapefile](packages/ready/roads/national_stadium_roads.zip) · [KMZ](packages/ready/roads/national_stadium_roads.kmz) | Own work |
| [Provincial roads 2201-2232](data/roads/provincial_roads.geojson) | [Shapefile](packages/ready/roads/provincial_roads.zip) · [KMZ](packages/ready/roads/provincial_roads.kmz) | Own work |
| [Solari roads (EO24)](data/roads/solari_roads.geojson) | [Shapefile](packages/ready/roads/solari_roads.zip) · [KMZ](packages/ready/roads/solari_roads.kmz) | Own work |
| [Traffic Training Park roads](data/roads/traffic_training_park_roads.geojson) | [Shapefile](packages/ready/roads/traffic_training_park_roads.zip) · [KMZ](packages/ready/roads/traffic_training_park_roads.kmz) | Own work |

</details>

<details>
<summary><b>trails</b> · Trails and pedestrian paths (7)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Trails of central Corfu](data/trails/central_corfu_trails.geojson) | [Shapefile](packages/ready/trails/central_corfu_trails.zip) · [KMZ](packages/ready/trails/central_corfu_trails.kmz) | Own work |
| [Paths of Corfu town and Vido](data/trails/corfu_town_paths.geojson) | [Shapefile](packages/ready/trails/corfu_town_paths.zip) · [KMZ](packages/ready/trails/corfu_town_paths.kmz) | Own work |
| [Walkways of Corfu town and villages (March 2023)](data/trails/corfu_town_walkways.geojson) | [Shapefile](packages/ready/trails/corfu_town_walkways.zip) · [KMZ](packages/ready/trails/corfu_town_walkways.kmz) | Own work |
| [Paths of the fortresses](data/trails/fortress_paths.geojson) | [Shapefile](packages/ready/trails/fortress_paths.zip) · [KMZ](packages/ready/trails/fortress_paths.kmz) | Own work |
| [Trails of north Corfu](data/trails/north_corfu_trails.geojson) | [Shapefile](packages/ready/trails/north_corfu_trails.zip) · [KMZ](packages/ready/trails/north_corfu_trails.kmz) | Own work |
| [Trails of south Corfu](data/trails/south_corfu_trails.geojson) | [Shapefile](packages/ready/trails/south_corfu_trails.zip) · [KMZ](packages/ready/trails/south_corfu_trails.kmz) | Own work |
| [Waymarked trails of central Corfu](data/trails/waymarked_trails_central_corfu.geojson) | [Shapefile](packages/reference/trails/waymarked_trails_central_corfu.zip) | Unknown |

</details>

<details>
<summary><b>transit</b> · Bus stops, lines, and stations (8)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [City bus stops (table)](data/transit/city_bus_stops.csv) |  | Own work |
| [City bus stops](data/transit/city_bus_stops.geojson) | [Shapefile](packages/reference/transit/city_bus_stops.zip) | Own work |
| [Intercity bus lines](data/transit/intercity_bus_lines.geojson) | [Shapefile](packages/reference/transit/intercity_bus_lines.zip) | Own work |
| [Intercity bus lines (JSON)](data/transit/intercity_bus_lines.json) |  | Own work |
| [Intercity bus station platforms](data/transit/intercity_bus_platforms.geojson) | [Shapefile](packages/reference/transit/intercity_bus_platforms.zip) | Own work |
| [Intercity bus station](data/transit/intercity_bus_station.geojson) | [Shapefile](packages/ready/transit/intercity_bus_station.zip) · [KMZ](packages/ready/transit/intercity_bus_station.kmz) | Own work |
| [Intercity bus stops (table)](data/transit/intercity_bus_stops.csv) |  | Own work |
| [Intercity bus stops](data/transit/intercity_bus_stops.geojson) | [Shapefile](packages/reference/transit/intercity_bus_stops.zip) | Own work |

</details>

<details>
<summary><b>water</b> · Water bodies (6)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Aqualand pools and slides](data/water/aqualand_pools.geojson) | [Shapefile](packages/ready/water/aqualand_pools.zip) · [KMZ](packages/ready/water/aqualand_pools.kmz) | Own work |
| [Bays and straits](data/water/bays_and_straits.geojson) | [Shapefile](packages/ready/water/bays_and_straits.zip) · [KMZ](packages/ready/water/bays_and_straits.kmz) | Own work |
| [Lagoons](data/water/lagoons.geojson) | [Shapefile](packages/ready/water/lagoons.zip) · [KMZ](packages/ready/water/lagoons.kmz) | Own work |
| [Ponds and fountains](data/water/ponds_and_fountains.geojson) | [Shapefile](packages/ready/water/ponds_and_fountains.zip) · [KMZ](packages/ready/water/ponds_and_fountains.kmz) | Own work |
| [Ports and marinas](data/water/ports_and_marinas.geojson) | [Shapefile](packages/ready/water/ports_and_marinas.zip) · [KMZ](packages/ready/water/ports_and_marinas.kmz) | Own work |
| [Rivers and canals](data/water/rivers_and_canals.geojson) | [Shapefile](packages/ready/water/rivers_and_canals.zip) · [KMZ](packages/ready/water/rivers_and_canals.kmz) | Own work |

</details>

<details>
<summary><b>municipal</b> · Open data of the municipality (12)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Air emissions of human activities](data/municipal/air_emissions.geojson) | [Shapefile](packages/reference/municipal/air_emissions.zip) | Municipality of Corfu |
| [City blocks of the 2021 census](data/municipal/city_blocks_2021.geojson) | [Shapefile](packages/reference/municipal/city_blocks_2021.zip) | Municipality of Corfu |
| [Fire hydrants](data/municipal/fire_hydrants.geojson) | [Shapefile](packages/reference/municipal/fire_hydrants.zip) | Municipality of Corfu |
| [Forest map amendment 2022](data/municipal/forest_map_amendment_2022) | [Shapefile](packages/reference/municipal/forest_map_amendment_2022.zip) | Municipality of Corfu |
| [Forest map (ratified)](data/municipal/forest_map_ratified) | [Shapefile](packages/reference/municipal/forest_map_ratified.zip) | Municipality of Corfu |
| [Geological faults](data/municipal/geological_faults.geojson) | [Shapefile](packages/reference/municipal/geological_faults.zip) | Municipality of Corfu |
| [Geological map](data/municipal/geological_map.geojson) | [Shapefile](packages/reference/municipal/geological_map.zip) | Municipality of Corfu |
| [Areas of monuments](data/municipal/monument_areas.geojson) | [Shapefile](packages/reference/municipal/monument_areas.zip) | Municipality of Corfu |
| [Optical fibre routes](data/municipal/optical_fibre_routes.geojson) | [Shapefile](packages/reference/municipal/optical_fibre_routes.zip) | Municipality of Corfu |
| [Population by community, 2011](data/municipal/population_2011.geojson) | [Shapefile](packages/reference/municipal/population_2011.zip) | Municipality of Corfu |
| [Protected places](data/municipal/protected_places.geojson) | [Shapefile](packages/reference/municipal/protected_places.zip) | Municipality of Corfu |
| [Slate quarries](data/municipal/slate_quarries.geojson) | [Shapefile](packages/reference/municipal/slate_quarries.zip) | Municipality of Corfu |

</details>

<details>
<summary><b>other</b> · Other layers (17)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Antennas](data/other/antennas.geojson) | [Shapefile](packages/reference/other/antennas.zip) | Municipality of Corfu |
| [Archaeological sites](data/other/archaeological_sites.geojson) | [Shapefile](packages/reference/other/archaeological_sites.zip) | Municipality of Corfu |
| [City wall lines](data/other/city_wall_lines.geojson) | [Shapefile](packages/reference/other/city_wall_lines.zip) | Own work |
| [Contour lines 25 m](data/other/contours_25m.geojson) | [Shapefile](packages/reference/other/contours_25m.zip) | Municipality of Corfu |
| [Contour lines 5 m](data/other/contours_5m) | [Shapefile](packages/reference/other/contours_5m.zip) | Municipality of Corfu |
| [Hillshade (link to the municipal map server)](data/other/hillshade_link.kml) |  | Municipality of Corfu |
| [General Hospital indoor rooms](data/other/hospital_indoor_rooms.geojson) | [Shapefile](packages/reference/other/hospital_indoor_rooms.zip) | Own work |
| [Orthophoto tile index 1:5000](data/other/orthophoto_tile_index.geojson) | [Shapefile](packages/reference/other/orthophoto_tile_index.zip) | Municipality of Corfu |
| [Outdoor advertising spots](data/other/outdoor_advertising.geojson) | [Shapefile](packages/reference/other/outdoor_advertising.zip) | Municipality of Corfu |
| [Place names (ELSTAT)](data/other/place_names_elstat.geojson) | [Shapefile](packages/reference/other/place_names_elstat.zip) | Municipality of Corfu |
| [Junctions of the national roads](data/other/road_junctions.geojson) | [Shapefile](packages/reference/other/road_junctions.zip) | Own work |
| [Roof parts and columns of landmarks](data/other/roof_and_column_details.geojson) | [Shapefile](packages/reference/other/roof_and_column_details.zip) | Own work |
| [Entrances of fortresses and Achilleion](data/other/site_entrances.geojson) | [Shapefile](packages/reference/other/site_entrances.zip) | Own work |
| [Street lights](data/other/street_lights.geojson) | [Shapefile](packages/reference/other/street_lights.zip) | Municipality of Corfu |
| [Underground bins](data/other/underground_bins.geojson) | [Shapefile](packages/reference/other/underground_bins.zip) | Municipality of Corfu |
| [Water abstraction points](data/other/water_abstraction_points.geojson) | [Shapefile](packages/reference/other/water_abstraction_points.zip) | Municipality of Corfu |
| [Start and end points of the waymarked trails](data/other/waymarked_trail_points.geojson) | [Shapefile](packages/reference/other/waymarked_trail_points.zip) | Unknown |

</details>

<details>
<summary><b>other_places</b> · Outside Corfu (4)</summary>

| Map | For other programs | Source |
| :--- | :--- | :--- |
| [Lycabettus funicular line, Athens](other_places/athens/other/lycabettus_funicular_line.geojson) | [Shapefile](packages/reference/other_places/athens/other/lycabettus_funicular_line.zip) | Own work |
| [Lycabettus funicular stations, Athens](other_places/athens/transit/lycabettus_funicular_stations.geojson) | [Shapefile](packages/ready/other_places/athens/transit/lycabettus_funicular_stations.zip) · [KMZ](packages/ready/other_places/athens/transit/lycabettus_funicular_stations.kmz) | Own work |
| [Municipal district borders 2009, Greece](other_places/greece/other/municipal_district_borders_2009) | [Shapefile](packages/reference/other_places/greece/other/municipal_district_borders_2009.zip) | Municipality of Corfu |
| [Public Wi-Fi spots, Greece](other_places/greece/other/public_wifi.geojson) | [Shapefile](packages/reference/other_places/greece/other/public_wifi.zip) | Municipality of Corfu |

</details>

<!-- datasets:end -->

---

## 🚧 Easter road closures

From 2026, the same town streets close every year, at the same hours. Only the dates change, because they follow Orthodox Easter.

| Day | Closed |
| :--- | :--- |
| Palm Sunday | 06:00-15:00 |
| Holy Thursday | 18:00-24:00 |
| Good Friday | 14:00-24:00 |
| Holy Saturday | 07:00-14:00 and 19:00-24:00 |

Each folder, for example [closures/2027/](closures/2027/), has one file for Palm Sunday and one for Holy Week. The year 2024 was a little different: fewer streets closed on Palm Sunday, some of them from 08:00 or 10:00, and there was also a closure on Holy Wednesday, 18:00-24:00.

---

## 🔧 What the scripts do

You do not need them to see or download the data. They are only for changes.

| Script | What it does | When to run it |
| :--- | :--- | :--- |
| [fetch.py](scripts/fetch.py) | Downloads [part of the municipal data](docs/data_sources.md#municipality-of-corfu) and the register of charging stations again | When you want newer data. It takes about 10 minutes. |
| [convert.py](scripts/convert.py) | Turns your own CSV, KML, or GeoJSON file into the fields of its folder | When you add a layer |
| [buses.py](scripts/buses.py) | Draws the bus maps from the CSV and JSON files | When you change a stop or a line |
| [easter.py](scripts/easter.py) | Finds the date of Easter and writes the road closures of each year | When a street or an hour changes |
| [catalog.py](scripts/catalog.py) | Writes the tables of both README files from `catalog.csv` | When you change the catalog |
| [check.py](scripts/check.py) | Checks that every file opens and has correct fields | Before each commit |
| [export.py](scripts/export.py) | Builds the `packages/` folder again | When something changes in `data/` or `closures/` |

[geo.py](scripts/geo.py) and [schema.py](scripts/schema.py) do not run alone. The first one reads and writes shapes. The second one holds the fields of each type.

With Docker you do not need to install Python. This command runs the check and then `export.py`:

```shell
docker compose run --rm gis
```

To run one script:

```shell
docker compose run --rm gis python scripts/fetch.py
```

Without Docker, use Python 3.12:

```shell
pip install -r requirements.txt
python scripts/check.py
```

---

## ✅ Automatic checks

GitHub runs [check.yml](.github/workflows/check.yml) on every push to `main` and on every pull request. It stops when it finds one of these problems:

- a file name with spaces, capital letters, or Greek letters
- a file that does not open, or a map over 10 MB
- a broken shape, a repeated `ID`, or a point outside Corfu
- a layer without a row in the catalog, or a `packages/ready/` layer without a required field
- a field with personal data
- `packages/`, bus maps, road closures, or README files that do not match their source files
- an error in the scripts

---

## 🤝 Contributing

To report a mistake, open an [issue](../../issues).

To correct a layer that exists, change its file in `data/`, for example with QGIS. Keep the `ID` of each feature and continue from step 4. Do not run `convert.py`, because it writes the fields again.

For bus stops and bus lines, change the CSV or JSON file in [data/transit/](data/transit/), run `python scripts/buses.py`, and continue from step 4.

For the Easter road closures, change the streets in [closures/streets.geojson](closures/streets.geojson) or the hours in [easter.py](scripts/easter.py). Then run `python scripts/easter.py` and continue from step 4.

To add a layer:

1. Export the layer as CSV, KML, or GeoJSON. Do not use Excel, because it cuts long shapes.
2. Convert it. The folder sets the type:
   ```shell
   python scripts/convert.py export.kml data/trails/my_new_paths.geojson
   ```
3. Add a row to [data/catalog.csv](data/catalog.csv). The `package` column takes `ready`, `reference`, or `none`. The `source` column takes only the sources of the `SOURCES` list in [catalog.py](scripts/catalog.py), so add a new source there first.
4. Update and check:
   ```shell
   python scripts/catalog.py
   python scripts/export.py
   python scripts/check.py
   ```
5. Open a pull request.

All the layers use **WGS 84** (`EPSG:4326`). A few columns of the municipal data hold coordinates of the **Greek Grid** (`EPSG:2100`).

---

## 📄 Licence

Each layer has its own licence, in the `licence` column of [catalog.csv](data/catalog.csv). [docs/data_sources.md](docs/data_sources.md) lists the credits.

- **Own work:** [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) or [CC0 1.0](LICENSE), as the catalog says. If you publish a database that you made from an ODbL layer, it must stay under ODbL. The bus data is an exception, because it comes from the websites of the bus companies.
- **Municipal data:** many layers are CC BY 4.0. The layers with ELSTAT data, such as the house numbers and the postal codes, have no clear licence. The ratified forest map, the land parcels, and the monuments are for non-commercial use only.
- **Public charging stations:** Ministry of Infrastructure and Transport, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **Scripts:** [CC0 1.0](LICENSE).
