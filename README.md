<p align="center">
  <a href="README.md"><img src="https://img.shields.io/badge/Ελληνικά-0D5EAF?style=for-the-badge" alt="Ελληνικά"></a>
  <a href="README.en.md"><img src="https://img.shields.io/badge/English-lightgrey?style=for-the-badge" alt="English"></a>
</p>

<img src="https://static.vecteezy.com/system/resources/previews/030/933/668/non_2x/doodle-freehand-drawing-of-corfu-island-map-free-png.png" alt="Περίγραμμα της Κέρκυρας" width="40px" align="right">

# Γεωχωρικά δεδομένα της Κέρκυρας

[![Έλεγχος δεδομένων](https://github.com/georgekrds/Corfu-GIS-Data/actions/workflows/check.yml/badge.svg)](https://github.com/georgekrds/Corfu-GIS-Data/actions/workflows/check.yml)
[![GeoJSON](https://img.shields.io/badge/GeoJSON-F7DF1E?style=flat&logo=json&logoColor=black)](data/)
[![Shapefile, KMZ](https://img.shields.io/badge/Shapefile%20%7C%20KMZ-2563EB?style=flat)](packages/)
[![QGIS, Python](https://img.shields.io/badge/QGIS%20%7C%20Python-589632?style=flat&logo=qgis&logoColor=white)](scripts/)

Ανοικτή συλλογή με επίπεδα χάρτη για την **Κέρκυρα**: δρόμοι, μονοπάτια, κτίρια, νερά, πάρκα, λεωφορεία, φορτιστές ηλεκτρικών οχημάτων και τα ανοικτά δεδομένα του δήμου.

![Πέντε χάρτες που εναλλάσσονται: το νησί, η πόλη, οι στάσεις λεωφορείων, η γεωλογία και οι κλειστοί δρόμοι του Πάσχα.](docs/images/el/slideshow.gif)

<details>
<summary>Δες τις εικόνες μία μία</summary>

![Όλο το νησί με εθνικούς και επαρχιακούς δρόμους, μονοπάτια και ισοϋψείς.](docs/images/el/island.png)

![Η πόλη με κτίρια, πεζόδρομους, τείχη και πάρκα.](docs/images/el/town.png)

![Οι στάσεις του Αστικού και του Υπεραστικού ΚΤΕΛ.](docs/images/el/buses.png)

![Τα πετρώματα και τα ρήγματα του νησιού.](docs/images/el/geology.png)

![Οι δρόμοι της πόλης που κλείνουν το Πάσχα, με τις ώρες.](docs/images/el/easter.png)

</details>

> [!IMPORTANT]
> Τα δεδομένα είναι για ενημέρωση, έρευνα και εκπαίδευση. Έλεγξε την ακρίβειά τους πριν τα χρησιμοποιήσεις σε τεχνικό έργο ή για πλοήγηση.

---

## 👀 Δες τα δεδομένα

Σχεδόν κάθε επίπεδο υπάρχει σε δύο αντίγραφα:

| Αντίγραφο | Μορφή | Χρήση |
| :--- | :--- | :--- |
| [data/](data/) και [closures/](closures/) | GeoJSON | Για να δεις τον χάρτη εδώ. Άνοιξε ένα αρχείο `.geojson` και το GitHub τον σχεδιάζει. |
| [packages/ready/](packages/ready/) | Shapefile και KMZ, και GeoJSON για τους κλειστούς δρόμους | Για να ανεβάσεις ή να ανοίξεις το επίπεδο σε άλλο πρόγραμμα. Τα πεδία είναι ελεγμένα και η άδεια επιτρέπει και εμπορική χρήση, με τους [όρους της](#-άδεια). |
| [packages/reference/](packages/reference/) | Shapefile, και GeoJSON για τους κλειστούς δρόμους | Τα υπόλοιπα επίπεδα. Η άδειά τους έχει περιορισμούς ή δεν είναι σαφής, δεν έχουν τυποποιημένα πεδία, αλλάζουν κάθε μέρα, ή αφορούν χρονιά που πέρασε. |

Το GitHub δεν σχεδιάζει χάρτη πάνω από 10 MB. Γι' αυτό τα μεγάλα επίπεδα είναι φάκελοι με κομμάτια, από τον βορρά προς τον νότο: `part_1.geojson`, `part_2.geojson` και ούτω καθεξής. Στο `packages/` το ίδιο επίπεδο είναι ένα ενιαίο αρχείο.

---

## 📂 Δομή

```mermaid
flowchart LR
    src(["Δήμος, μητρώα,<br>δική μου δουλειά"]) -->|"fetch.py, convert.py"| data["<b>data/</b><br>GeoJSON για το GitHub"]
    data -->|"check.py"| ok{"Σωστά;"}
    ok -->|"export.py"| ready["<b>packages/ready/</b><br>για ανέβασμα"]
    ok -->|"export.py"| ref["<b>packages/reference/</b><br>για αναφορά"]

    classDef main fill:#dbeafe,stroke:#2563eb,color:#172554
    classDef leaf fill:#f1f5f9,stroke:#94a3b8,color:#0f172a
    class data main
    class ready,ref,ok,src leaf
```

| Φάκελος | Τι έχει |
| :--- | :--- |
| [data/](data/) | Τα επίπεδα, ένας φάκελος για κάθε είδος. Το [catalog.csv](data/catalog.csv) γράφει πηγή και άδεια για το καθένα. |
| [data/municipal/](data/municipal/) | Ανοικτά δεδομένα του δήμου: κρουνοί, γεωλογικός και δασικός χάρτης, μνημεία, εκπομπές και άλλα |
| [closures/](closures/) | [Κλειστοί δρόμοι του Πάσχα](#-κλειστοί-δρόμοι-του-πάσχα), ένας φάκελος για το 2024 και για κάθε χρονιά από το 2026 ως το 2037 |
| [packages/](packages/) | Το δεύτερο αντίγραφο, για άλλα προγράμματα |
| [other_places/](other_places/) | Επίπεδα εκτός Κέρκυρας |
| [models/old_fortress/](models/old_fortress/) | Τρισδιάστατο μοντέλο του Παλαιού Φρουρίου από φωτογραφίες drone |
| [docs/](docs/) | [Πηγές και άδειες](docs/data_sources.md), [χάρτης αναφοράς του νησιού](docs/maps/orientation_map_2016.pdf), [πινακίδες δρόμων](docs/road_signs/) |
| [scripts/](scripts/) | Τα προγράμματα που περιγράφονται παρακάτω |

---

## 🧭 Επίπεδα

<!-- datasets:start -->

<details>
<summary><b>addresses</b> · Διευθύνσεις (1)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Αριθμοί οδών](data/addresses/house_numbers.geojson) | [Shapefile](packages/reference/addresses/house_numbers.zip) | Δήμος Κέρκυρας |

</details>

<details>
<summary><b>bicycle</b> · Ποδηλατόδρομοι (2)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Ποδηλατόδρομοι πόλης Κέρκυρας](data/bicycle/corfu_town_cycleways.geojson) | [Shapefile](packages/ready/bicycle/corfu_town_cycleways.zip) · [KMZ](packages/ready/bicycle/corfu_town_cycleways.kmz) | Δική μου δουλειά |
| [Κοινόχρηστες διαδρομές Παλαιού Λιμανιού](data/bicycle/old_port_shared_paths.geojson) | [Shapefile](packages/ready/bicycle/old_port_shared_paths.zip) · [KMZ](packages/ready/bicycle/old_port_shared_paths.kmz) | Δική μου δουλειά |

</details>

<details>
<summary><b>boundaries</b> · Διοικητικά και ταχυδρομικά όρια (3)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Συνοικίες και τοπωνύμια](data/boundaries/localities.geojson) | [Shapefile](packages/reference/boundaries/localities.zip) | Δική μου δουλειά |
| [Κοινότητες (Καλλικράτης)](data/boundaries/municipal_communities.geojson) | [Shapefile](packages/reference/boundaries/municipal_communities.zip) | Δήμος Κέρκυρας |
| [Ταχυδρομικοί κώδικες](data/boundaries/postal_codes.geojson) | [Shapefile](packages/reference/boundaries/postal_codes.zip) | Δήμος Κέρκυρας |

</details>

<details>
<summary><b>buildings</b> · Κτίρια (11)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Κτίρια αεροδρομίου](data/buildings/airport_buildings.geojson) | [Shapefile](packages/ready/buildings/airport_buildings.zip) · [KMZ](packages/ready/buildings/airport_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια Aqualand](data/buildings/aqualand_buildings.geojson) | [Shapefile](packages/ready/buildings/aqualand_buildings.zip) · [KMZ](packages/ready/buildings/aqualand_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια λιμανιού Κέρκυρας](data/buildings/corfu_port_buildings.geojson) | [Shapefile](packages/ready/buildings/corfu_port_buildings.zip) · [KMZ](packages/ready/buildings/corfu_port_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια πόλης Κέρκυρας](data/buildings/corfu_town_buildings.geojson) | [Shapefile](packages/ready/buildings/corfu_town_buildings.zip) · [KMZ](packages/ready/buildings/corfu_town_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια Γενικού Νοσοκομείου](data/buildings/hospital_buildings.geojson) | [Shapefile](packages/ready/buildings/hospital_buildings.zip) · [KMZ](packages/ready/buildings/hospital_buildings.kmz) | Δική μου δουλειά |
| [Σημαντικά κτίρια πόλης Κέρκυρας](data/buildings/landmark_buildings.geojson) | [Shapefile](packages/ready/buildings/landmark_buildings.zip) · [KMZ](packages/ready/buildings/landmark_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια Μον Ρεπό](data/buildings/mon_repos_buildings.geojson) | [Shapefile](packages/ready/buildings/mon_repos_buildings.zip) · [KMZ](packages/ready/buildings/mon_repos_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια Εθνικού Σταδίου](data/buildings/national_stadium_buildings.geojson) | [Shapefile](packages/ready/buildings/national_stadium_buildings.zip) · [KMZ](packages/ready/buildings/national_stadium_buildings.kmz) | Δική μου δουλειά |
| [Τείχη Παλαιάς Πόλης](data/buildings/old_city_walls.geojson) | [Shapefile](packages/ready/buildings/old_city_walls.zip) · [KMZ](packages/ready/buildings/old_city_walls.kmz) | Δική μου δουλειά |
| [Κτίρια Παλαιού Φρουρίου](data/buildings/old_fortress_buildings.geojson) | [Shapefile](packages/ready/buildings/old_fortress_buildings.zip) · [KMZ](packages/ready/buildings/old_fortress_buildings.kmz) | Δική μου δουλειά |
| [Κτίρια και μνημεία Σπιανάδας](data/buildings/spianada_buildings.geojson) | [Shapefile](packages/ready/buildings/spianada_buildings.zip) · [KMZ](packages/ready/buildings/spianada_buildings.kmz) | Δική μου δουλειά |

</details>

<details>
<summary><b>charging</b> · Δημόσιοι φορτιστές ηλεκτρικών οχημάτων (1)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Δημόσιοι φορτιστές](data/charging/public_chargers.geojson) | [Shapefile](packages/reference/charging/public_chargers.zip) | Υπουργείο Υποδομών και Μεταφορών |

</details>

<details>
<summary><b>closures</b> · Κλειστοί δρόμοι (27)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Μεγάλη Εβδομάδα 2024, 1-4 Μαΐου](closures/2024/holy_week_2024.geojson) | [GeoJSON](packages/reference/closures/2024/holy_week_2024.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2024, 28 Απριλίου](closures/2024/palm_sunday_2024.geojson) | [GeoJSON](packages/reference/closures/2024/palm_sunday_2024.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2026, 9-11 Απριλίου](closures/2026/holy_week_2026.geojson) | [GeoJSON](packages/reference/closures/2026/holy_week_2026.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2026, 5 Απριλίου](closures/2026/palm_sunday_2026.geojson) | [GeoJSON](packages/reference/closures/2026/palm_sunday_2026.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2027, 29 Απριλίου - 1 Μαΐου](closures/2027/holy_week_2027.geojson) | [GeoJSON](packages/ready/closures/2027/holy_week_2027.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2027, 25 Απριλίου](closures/2027/palm_sunday_2027.geojson) | [GeoJSON](packages/ready/closures/2027/palm_sunday_2027.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2028, 13-15 Απριλίου](closures/2028/holy_week_2028.geojson) | [GeoJSON](packages/ready/closures/2028/holy_week_2028.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2028, 9 Απριλίου](closures/2028/palm_sunday_2028.geojson) | [GeoJSON](packages/ready/closures/2028/palm_sunday_2028.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2029, 5-7 Απριλίου](closures/2029/holy_week_2029.geojson) | [GeoJSON](packages/ready/closures/2029/holy_week_2029.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2029, 1 Απριλίου](closures/2029/palm_sunday_2029.geojson) | [GeoJSON](packages/ready/closures/2029/palm_sunday_2029.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2030, 25-27 Απριλίου](closures/2030/holy_week_2030.geojson) | [GeoJSON](packages/ready/closures/2030/holy_week_2030.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2030, 21 Απριλίου](closures/2030/palm_sunday_2030.geojson) | [GeoJSON](packages/ready/closures/2030/palm_sunday_2030.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2031, 10-12 Απριλίου](closures/2031/holy_week_2031.geojson) | [GeoJSON](packages/ready/closures/2031/holy_week_2031.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2031, 6 Απριλίου](closures/2031/palm_sunday_2031.geojson) | [GeoJSON](packages/ready/closures/2031/palm_sunday_2031.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2032, 29 Απριλίου - 1 Μαΐου](closures/2032/holy_week_2032.geojson) | [GeoJSON](packages/ready/closures/2032/holy_week_2032.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2032, 25 Απριλίου](closures/2032/palm_sunday_2032.geojson) | [GeoJSON](packages/ready/closures/2032/palm_sunday_2032.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2033, 21-23 Απριλίου](closures/2033/holy_week_2033.geojson) | [GeoJSON](packages/ready/closures/2033/holy_week_2033.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2033, 17 Απριλίου](closures/2033/palm_sunday_2033.geojson) | [GeoJSON](packages/ready/closures/2033/palm_sunday_2033.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2034, 6-8 Απριλίου](closures/2034/holy_week_2034.geojson) | [GeoJSON](packages/ready/closures/2034/holy_week_2034.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2034, 2 Απριλίου](closures/2034/palm_sunday_2034.geojson) | [GeoJSON](packages/ready/closures/2034/palm_sunday_2034.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2035, 26-28 Απριλίου](closures/2035/holy_week_2035.geojson) | [GeoJSON](packages/ready/closures/2035/holy_week_2035.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2035, 22 Απριλίου](closures/2035/palm_sunday_2035.geojson) | [GeoJSON](packages/ready/closures/2035/palm_sunday_2035.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2036, 17-19 Απριλίου](closures/2036/holy_week_2036.geojson) | [GeoJSON](packages/ready/closures/2036/holy_week_2036.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2036, 13 Απριλίου](closures/2036/palm_sunday_2036.geojson) | [GeoJSON](packages/ready/closures/2036/palm_sunday_2036.geojson) | Δική μου δουλειά |
| [Μεγάλη Εβδομάδα 2037, 2-4 Απριλίου](closures/2037/holy_week_2037.geojson) | [GeoJSON](packages/ready/closures/2037/holy_week_2037.geojson) | Δική μου δουλειά |
| [Κυριακή των Βαΐων 2037, 29 Μαρτίου](closures/2037/palm_sunday_2037.geojson) | [GeoJSON](packages/ready/closures/2037/palm_sunday_2037.geojson) | Δική μου δουλειά |
| [Δρόμοι που κλείνουν το Πάσχα](closures/streets.geojson) |  | Δική μου δουλειά |

</details>

<details>
<summary><b>parcels</b> · Γεωτεμάχια (1)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Γεωτεμάχια Κτηματολογίου](data/parcels/land_parcels) | [Shapefile](packages/reference/parcels/land_parcels.zip) | Δήμος Κέρκυρας |

</details>

<details>
<summary><b>parking</b> · Χώροι στάθμευσης (2)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Στάθμευση Γενικού Νοσοκομείου](data/parking/hospital_parking.geojson) | [Shapefile](packages/ready/parking/hospital_parking.zip) · [KMZ](packages/ready/parking/hospital_parking.kmz) | Δική μου δουλειά |
| [Χώροι στάθμευσης](data/parking/parking_areas.geojson) | [Shapefile](packages/ready/parking/parking_areas.zip) · [KMZ](packages/ready/parking/parking_areas.kmz) | Δική μου δουλειά |

</details>

<details>
<summary><b>parks</b> · Πάρκα και προστατευόμενες περιοχές (11)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Παραλίες](data/parks/beaches.geojson) | [Shapefile](packages/ready/parks/beaches.zip) · [KMZ](packages/ready/parks/beaches.kmz) | Δική μου δουλειά |
| [Κοιμητήρια](data/parks/cemeteries.geojson) | [Shapefile](packages/ready/parks/cemeteries.zip) · [KMZ](packages/ready/parks/cemeteries.kmz) | Δική μου δουλειά |
| [Φρούρια](data/parks/fortresses.geojson) | [Shapefile](packages/ready/parks/fortresses.zip) · [KMZ](packages/ready/parks/fortresses.kmz) | Δική μου δουλειά |
| [Χώροι πρασίνου και δάση](data/parks/green_spaces.geojson) | [Shapefile](packages/reference/parks/green_spaces.zip) | Δική μου δουλειά |
| [Περιοχές Natura 2000](data/parks/natura_2000_sites.geojson) | [Shapefile](packages/ready/parks/natura_2000_sites.zip) · [KMZ](packages/ready/parks/natura_2000_sites.kmz) | Δήμος Κέρκυρας |
| [Ερημίτης και Αλυκές Λευκίμμης](data/parks/nature_areas.geojson) | [Shapefile](packages/ready/parks/nature_areas.zip) · [KMZ](packages/ready/parks/nature_areas.kmz) | Δική μου δουλειά |
| [Πάρκα και κήποι](data/parks/parks_and_gardens.geojson) | [Shapefile](packages/ready/parks/parks_and_gardens.zip) · [KMZ](packages/ready/parks/parks_and_gardens.kmz) | Δική μου δουλειά |
| [Παιδικές χαρές](data/parks/playgrounds.geojson) | [Shapefile](packages/ready/parks/playgrounds.zip) · [KMZ](packages/ready/parks/playgrounds.kmz) | Δική μου δουλειά |
| [Γήπεδα](data/parks/sports_pitches.geojson) | [Shapefile](packages/ready/parks/sports_pitches.zip) · [KMZ](packages/ready/parks/sports_pitches.kmz) | Δική μου δουλειά |
| [Πλατείες](data/parks/town_squares.geojson) | [Shapefile](packages/ready/parks/town_squares.zip) · [KMZ](packages/ready/parks/town_squares.kmz) | Δική μου δουλειά |
| [Καταφύγια άγριας ζωής](data/parks/wildlife_refuges.geojson) | [Shapefile](packages/ready/parks/wildlife_refuges.zip) · [KMZ](packages/ready/parks/wildlife_refuges.kmz) | Δήμος Κέρκυρας |

</details>

<details>
<summary><b>poi</b> · Σημεία ενδιαφέροντος (9)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Ονόματα όρμων και κόλπων](data/poi/bay_names.geojson) | [Shapefile](packages/ready/poi/bay_names.zip) · [KMZ](packages/ready/poi/bay_names.kmz) | Δική μου δουλειά |
| [Ακρωτήρια](data/poi/capes.geojson) | [Shapefile](packages/ready/poi/capes.zip) · [KMZ](packages/ready/poi/capes.kmz) | Δική μου δουλειά |
| [Ναοί](data/poi/churches.geojson) | [Shapefile](packages/ready/poi/churches.zip) · [KMZ](packages/ready/poi/churches.kmz) | Δική μου δουλειά |
| [ΚΕΠ](data/poi/citizen_service_centres.geojson) | [Shapefile](packages/ready/poi/citizen_service_centres.zip) · [KMZ](packages/ready/poi/citizen_service_centres.kmz) | Δήμος Κέρκυρας |
| [Κέντρα φροντίδας ηλικιωμένων](data/poi/elderly_care_centres.geojson) | [Shapefile](packages/ready/poi/elderly_care_centres.zip) · [KMZ](packages/ready/poi/elderly_care_centres.kmz) | Δήμος Κέρκυρας |
| [Κηρυγμένα μνημεία](data/poi/listed_monuments.geojson) | [Shapefile](packages/reference/poi/listed_monuments.zip) | Δήμος Κέρκυρας |
| [Βρεφονηπιακοί σταθμοί](data/poi/nurseries.geojson) | [Shapefile](packages/ready/poi/nurseries.zip) · [KMZ](packages/ready/poi/nurseries.kmz) | Δήμος Κέρκυρας |
| [Σχολεία και γραφεία εκπαίδευσης](data/poi/schools.geojson) | [Shapefile](packages/ready/poi/schools.zip) · [KMZ](packages/ready/poi/schools.kmz) | Δήμος Κέρκυρας |
| [Ονόματα πλατειών](data/poi/town_square_names.geojson) | [Shapefile](packages/ready/poi/town_square_names.zip) · [KMZ](packages/ready/poi/town_square_names.kmz) | Δική μου δουλειά |

</details>

<details>
<summary><b>roads</b> · Δρόμοι (13)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Δρόμοι Αγίου Προκοπίου](data/roads/agios_prokopios_roads.geojson) | [Shapefile](packages/ready/roads/agios_prokopios_roads.zip) · [KMZ](packages/ready/roads/agios_prokopios_roads.kmz) | Δική μου δουλειά |
| [Δρόμοι λιμανιού Κέρκυρας](data/roads/corfu_port_roads.geojson) | [Shapefile](packages/ready/roads/corfu_port_roads.zip) · [KMZ](packages/ready/roads/corfu_port_roads.kmz) | Δική μου δουλειά |
| [Δρόμοι Γενικού Νοσοκομείου](data/roads/hospital_roads.geojson) | [Shapefile](packages/ready/roads/hospital_roads.zip) · [KMZ](packages/ready/roads/hospital_roads.kmz) | Δική μου δουλειά |
| [Διορθώσεις χάρτη: χωριά Μέσης](data/roads/map_corrections_central_villages.geojson) | [Shapefile](packages/ready/roads/map_corrections_central_villages.zip) · [KMZ](packages/ready/roads/map_corrections_central_villages.kmz) | Δική μου δουλειά |
| [Διορθώσεις χάρτη: πόλη Κέρκυρας](data/roads/map_corrections_corfu_town.geojson) | [Shapefile](packages/ready/roads/map_corrections_corfu_town.zip) · [KMZ](packages/ready/roads/map_corrections_corfu_town.kmz) | Δική μου δουλειά |
| [Διορθώσεις χάρτη: νοσοκομείο](data/roads/map_corrections_hospital.geojson) | [Shapefile](packages/ready/roads/map_corrections_hospital.zip) · [KMZ](packages/ready/roads/map_corrections_hospital.kmz) | Δική μου δουλειά |
| [Διορθώσεις χάρτη: λιμάνι](data/roads/map_corrections_port.geojson) | [Shapefile](packages/ready/roads/map_corrections_port.zip) · [KMZ](packages/ready/roads/map_corrections_port.kmz) | Δική μου δουλειά |
| [Δρόμοι πάρκου Motocross](data/roads/motocross_park_roads.geojson) | [Shapefile](packages/ready/roads/motocross_park_roads.zip) · [KMZ](packages/ready/roads/motocross_park_roads.kmz) | Δική μου δουλειά |
| [Εθνικές οδοί ΕΟ24, ΕΟ25 και ο δρόμος Λευκίμμης (ΕΟ23)](data/roads/national_roads.geojson) | [Shapefile](packages/ready/roads/national_roads.zip) · [KMZ](packages/ready/roads/national_roads.kmz) | Δική μου δουλειά |
| [Δρόμοι Εθνικού Σταδίου](data/roads/national_stadium_roads.geojson) | [Shapefile](packages/ready/roads/national_stadium_roads.zip) · [KMZ](packages/ready/roads/national_stadium_roads.kmz) | Δική μου δουλειά |
| [Επαρχιακές οδοί 2201-2232](data/roads/provincial_roads.geojson) | [Shapefile](packages/ready/roads/provincial_roads.zip) · [KMZ](packages/ready/roads/provincial_roads.kmz) | Δική μου δουλειά |
| [Δρόμοι Σολάρι (ΕΟ24)](data/roads/solari_roads.geojson) | [Shapefile](packages/ready/roads/solari_roads.zip) · [KMZ](packages/ready/roads/solari_roads.kmz) | Δική μου δουλειά |
| [Δρόμοι Πάρκου Κυκλοφοριακής Αγωγής](data/roads/traffic_training_park_roads.geojson) | [Shapefile](packages/ready/roads/traffic_training_park_roads.zip) · [KMZ](packages/ready/roads/traffic_training_park_roads.kmz) | Δική μου δουλειά |

</details>

<details>
<summary><b>trails</b> · Μονοπάτια και πεζόδρομοι (7)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Μονοπάτια κεντρικής Κέρκυρας](data/trails/central_corfu_trails.geojson) | [Shapefile](packages/ready/trails/central_corfu_trails.zip) · [KMZ](packages/ready/trails/central_corfu_trails.kmz) | Δική μου δουλειά |
| [Διαδρομές πόλης Κέρκυρας και Βίδο](data/trails/corfu_town_paths.geojson) | [Shapefile](packages/ready/trails/corfu_town_paths.zip) · [KMZ](packages/ready/trails/corfu_town_paths.kmz) | Δική μου δουλειά |
| [Πεζόδρομοι πόλης και χωριών (Μάρτιος 2023)](data/trails/corfu_town_walkways.geojson) | [Shapefile](packages/ready/trails/corfu_town_walkways.zip) · [KMZ](packages/ready/trails/corfu_town_walkways.kmz) | Δική μου δουλειά |
| [Μονοπάτια φρουρίων](data/trails/fortress_paths.geojson) | [Shapefile](packages/ready/trails/fortress_paths.zip) · [KMZ](packages/ready/trails/fortress_paths.kmz) | Δική μου δουλειά |
| [Μονοπάτια βόρειας Κέρκυρας](data/trails/north_corfu_trails.geojson) | [Shapefile](packages/ready/trails/north_corfu_trails.zip) · [KMZ](packages/ready/trails/north_corfu_trails.kmz) | Δική μου δουλειά |
| [Μονοπάτια νότιας Κέρκυρας](data/trails/south_corfu_trails.geojson) | [Shapefile](packages/ready/trails/south_corfu_trails.zip) · [KMZ](packages/ready/trails/south_corfu_trails.kmz) | Δική μου δουλειά |
| [Σηματοδοτημένα μονοπάτια Μέσης Κέρκυρας](data/trails/waymarked_trails_central_corfu.geojson) | [Shapefile](packages/reference/trails/waymarked_trails_central_corfu.zip) | Άγνωστη |

</details>

<details>
<summary><b>transit</b> · Στάσεις, γραμμές και σταθμοί λεωφορείων (8)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Στάσεις Αστικού ΚΤΕΛ (πίνακας)](data/transit/city_bus_stops.csv) |  | Δική μου δουλειά |
| [Στάσεις Αστικού ΚΤΕΛ](data/transit/city_bus_stops.geojson) | [Shapefile](packages/reference/transit/city_bus_stops.zip) | Δική μου δουλειά |
| [Γραμμές Υπεραστικού ΚΤΕΛ](data/transit/intercity_bus_lines.geojson) | [Shapefile](packages/reference/transit/intercity_bus_lines.zip) | Δική μου δουλειά |
| [Γραμμές Υπεραστικού ΚΤΕΛ (JSON)](data/transit/intercity_bus_lines.json) |  | Δική μου δουλειά |
| [Αποβάθρες Υπεραστικού ΚΤΕΛ](data/transit/intercity_bus_platforms.geojson) | [Shapefile](packages/reference/transit/intercity_bus_platforms.zip) | Δική μου δουλειά |
| [Σταθμός Υπεραστικού ΚΤΕΛ](data/transit/intercity_bus_station.geojson) | [Shapefile](packages/ready/transit/intercity_bus_station.zip) · [KMZ](packages/ready/transit/intercity_bus_station.kmz) | Δική μου δουλειά |
| [Στάσεις Υπεραστικού ΚΤΕΛ (πίνακας)](data/transit/intercity_bus_stops.csv) |  | Δική μου δουλειά |
| [Στάσεις Υπεραστικού ΚΤΕΛ](data/transit/intercity_bus_stops.geojson) | [Shapefile](packages/reference/transit/intercity_bus_stops.zip) | Δική μου δουλειά |

</details>

<details>
<summary><b>water</b> · Νερά (6)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Πισίνες και τσουλήθρες Aqualand](data/water/aqualand_pools.geojson) | [Shapefile](packages/ready/water/aqualand_pools.zip) · [KMZ](packages/ready/water/aqualand_pools.kmz) | Δική μου δουλειά |
| [Όρμοι και στενά](data/water/bays_and_straits.geojson) | [Shapefile](packages/ready/water/bays_and_straits.zip) · [KMZ](packages/ready/water/bays_and_straits.kmz) | Δική μου δουλειά |
| [Λιμνοθάλασσες](data/water/lagoons.geojson) | [Shapefile](packages/ready/water/lagoons.zip) · [KMZ](packages/ready/water/lagoons.kmz) | Δική μου δουλειά |
| [Λίμνες και συντριβάνια](data/water/ponds_and_fountains.geojson) | [Shapefile](packages/ready/water/ponds_and_fountains.zip) · [KMZ](packages/ready/water/ponds_and_fountains.kmz) | Δική μου δουλειά |
| [Λιμάνια και μαρίνες](data/water/ports_and_marinas.geojson) | [Shapefile](packages/ready/water/ports_and_marinas.zip) · [KMZ](packages/ready/water/ports_and_marinas.kmz) | Δική μου δουλειά |
| [Ποτάμια και κανάλια](data/water/rivers_and_canals.geojson) | [Shapefile](packages/ready/water/rivers_and_canals.zip) · [KMZ](packages/ready/water/rivers_and_canals.kmz) | Δική μου δουλειά |

</details>

<details>
<summary><b>municipal</b> · Ανοικτά δεδομένα του δήμου (12)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Ατμοσφαιρικές εκπομπές](data/municipal/air_emissions.geojson) | [Shapefile](packages/reference/municipal/air_emissions.zip) | Δήμος Κέρκυρας |
| [Οικοδομικά τετράγωνα 2021](data/municipal/city_blocks_2021.geojson) | [Shapefile](packages/reference/municipal/city_blocks_2021.zip) | Δήμος Κέρκυρας |
| [Πυροσβεστικοί κρουνοί](data/municipal/fire_hydrants.geojson) | [Shapefile](packages/reference/municipal/fire_hydrants.zip) | Δήμος Κέρκυρας |
| [Τροποποίηση δασικού χάρτη 2022](data/municipal/forest_map_amendment_2022) | [Shapefile](packages/reference/municipal/forest_map_amendment_2022.zip) | Δήμος Κέρκυρας |
| [Κυρωμένος δασικός χάρτης](data/municipal/forest_map_ratified) | [Shapefile](packages/reference/municipal/forest_map_ratified.zip) | Δήμος Κέρκυρας |
| [Γεωλογικά ρήγματα](data/municipal/geological_faults.geojson) | [Shapefile](packages/reference/municipal/geological_faults.zip) | Δήμος Κέρκυρας |
| [Γεωλογικός χάρτης](data/municipal/geological_map.geojson) | [Shapefile](packages/reference/municipal/geological_map.zip) | Δήμος Κέρκυρας |
| [Μνημεία (πολύγωνα)](data/municipal/monument_areas.geojson) | [Shapefile](packages/reference/municipal/monument_areas.zip) | Δήμος Κέρκυρας |
| [Όδευση οπτικών ινών](data/municipal/optical_fibre_routes.geojson) | [Shapefile](packages/reference/municipal/optical_fibre_routes.zip) | Δήμος Κέρκυρας |
| [Πληθυσμός ανά κοινότητα 2011](data/municipal/population_2011.geojson) | [Shapefile](packages/reference/municipal/population_2011.zip) | Δήμος Κέρκυρας |
| [Προστατευόμενοι τόποι](data/municipal/protected_places.geojson) | [Shapefile](packages/reference/municipal/protected_places.zip) | Δήμος Κέρκυρας |
| [Λατομεία σχιστολιθικών](data/municipal/slate_quarries.geojson) | [Shapefile](packages/reference/municipal/slate_quarries.zip) | Δήμος Κέρκυρας |

</details>

<details>
<summary><b>other</b> · Άλλα επίπεδα (17)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Κεραίες](data/other/antennas.geojson) | [Shapefile](packages/reference/other/antennas.zip) | Δήμος Κέρκυρας |
| [Αρχαιολογικοί χώροι](data/other/archaeological_sites.geojson) | [Shapefile](packages/reference/other/archaeological_sites.zip) | Δήμος Κέρκυρας |
| [Γραμμές τειχών](data/other/city_wall_lines.geojson) | [Shapefile](packages/reference/other/city_wall_lines.zip) | Δική μου δουλειά |
| [Ισοϋψείς 25 μ.](data/other/contours_25m.geojson) | [Shapefile](packages/reference/other/contours_25m.zip) | Δήμος Κέρκυρας |
| [Ισοϋψείς 5 μ.](data/other/contours_5m) | [Shapefile](packages/reference/other/contours_5m.zip) | Δήμος Κέρκυρας |
| [Σκίαση αναγλύφου (σύνδεσμος)](data/other/hillshade_link.kml) |  | Δήμος Κέρκυρας |
| [Εσωτερικοί χώροι Γενικού Νοσοκομείου](data/other/hospital_indoor_rooms.geojson) | [Shapefile](packages/reference/other/hospital_indoor_rooms.zip) | Δική μου δουλειά |
| [Ευρετήριο ορθοφωτοχαρτών 1:5000](data/other/orthophoto_tile_index.geojson) | [Shapefile](packages/reference/other/orthophoto_tile_index.zip) | Δήμος Κέρκυρας |
| [Υπαίθριες διαφημίσεις](data/other/outdoor_advertising.geojson) | [Shapefile](packages/reference/other/outdoor_advertising.zip) | Δήμος Κέρκυρας |
| [Τοπωνύμια ΕΛΣΤΑΤ](data/other/place_names_elstat.geojson) | [Shapefile](packages/reference/other/place_names_elstat.zip) | Δήμος Κέρκυρας |
| [Κόμβοι εθνικών οδών](data/other/road_junctions.geojson) | [Shapefile](packages/reference/other/road_junctions.zip) | Δική μου δουλειά |
| [Στέγες και κίονες μνημείων](data/other/roof_and_column_details.geojson) | [Shapefile](packages/reference/other/roof_and_column_details.zip) | Δική μου δουλειά |
| [Είσοδοι φρουρίων και Αχιλλείου](data/other/site_entrances.geojson) | [Shapefile](packages/reference/other/site_entrances.zip) | Δική μου δουλειά |
| [Φωτιστικά δρόμων](data/other/street_lights.geojson) | [Shapefile](packages/reference/other/street_lights.zip) | Δήμος Κέρκυρας |
| [Υπόγειοι κάδοι](data/other/underground_bins.geojson) | [Shapefile](packages/reference/other/underground_bins.zip) | Δήμος Κέρκυρας |
| [Σημεία υδροληψίας](data/other/water_abstraction_points.geojson) | [Shapefile](packages/reference/other/water_abstraction_points.zip) | Δήμος Κέρκυρας |
| [Σημεία αρχής και τέλους σηματοδοτημένων μονοπατιών](data/other/waymarked_trail_points.geojson) | [Shapefile](packages/reference/other/waymarked_trail_points.zip) | Άγνωστη |

</details>

<details>
<summary><b>other_places</b> · Εκτός Κέρκυρας (4)</summary>

| Χάρτης | Για άλλα προγράμματα | Πηγή |
| :--- | :--- | :--- |
| [Γραμμή τελεφερίκ Λυκαβηττού, Αθήνα](other_places/athens/other/lycabettus_funicular_line.geojson) | [Shapefile](packages/reference/other_places/athens/other/lycabettus_funicular_line.zip) | Δική μου δουλειά |
| [Σταθμοί τελεφερίκ Λυκαβηττού, Αθήνα](other_places/athens/transit/lycabettus_funicular_stations.geojson) | [Shapefile](packages/ready/other_places/athens/transit/lycabettus_funicular_stations.zip) · [KMZ](packages/ready/other_places/athens/transit/lycabettus_funicular_stations.kmz) | Δική μου δουλειά |
| [Όρια δημοτικών διαμερισμάτων 2009, Ελλάδα](other_places/greece/other/municipal_district_borders_2009) | [Shapefile](packages/reference/other_places/greece/other/municipal_district_borders_2009.zip) | Δήμος Κέρκυρας |
| [Δημόσια Wi-Fi, Ελλάδα](other_places/greece/other/public_wifi.geojson) | [Shapefile](packages/reference/other_places/greece/other/public_wifi.zip) | Δήμος Κέρκυρας |

</details>

<!-- datasets:end -->

---

## 🚧 Κλειστοί δρόμοι του Πάσχα

Από το 2026 κλείνουν κάθε χρόνο οι ίδιοι δρόμοι της πόλης, τις ίδιες ώρες. Αλλάζουν μόνο οι ημερομηνίες, που ακολουθούν το ορθόδοξο Πάσχα.

| Ημέρα | Κλειστοί |
| :--- | :--- |
| Κυριακή των Βαΐων | 06:00-15:00 |
| Μεγάλη Πέμπτη | 18:00-24:00 |
| Μεγάλη Παρασκευή | 14:00-24:00 |
| Μεγάλο Σάββατο | 07:00-14:00 και 19:00-24:00 |

Κάθε φάκελος, για παράδειγμα ο [closures/2027/](closures/2027/), έχει ένα αρχείο για την Κυριακή των Βαΐων και ένα για τη Μεγάλη Εβδομάδα. Το 2024 διέφερε λίγο: την Κυριακή των Βαΐων έκλεισαν λιγότεροι δρόμοι, κάποιοι από τις 08:00 ή τις 10:00, και υπήρχε κλείσιμο και τη Μεγάλη Τετάρτη, 18:00-24:00.

---

## 🔧 Τι κάνουν τα scripts

Δεν τα χρειάζεσαι για να δεις ή να κατεβάσεις τα δεδομένα. Χρησιμεύουν μόνο όταν αλλάζει κάτι.

| Script | Τι κάνει | Πότε το τρέχεις |
| :--- | :--- | :--- |
| [fetch.py](scripts/fetch.py) | Κατεβάζει ξανά [μέρος των δεδομένων του δήμου](docs/data_sources.md#municipality-of-corfu) και το μητρώο φορτιστών | Όταν θέλεις νεότερα δεδομένα. Κρατάει περίπου 10 λεπτά. |
| [convert.py](scripts/convert.py) | Μετατρέπει ένα δικό σου αρχείο CSV, KML ή GeoJSON στα πεδία του φακέλου του | Όταν προσθέτεις επίπεδο |
| [buses.py](scripts/buses.py) | Σχεδιάζει τους χάρτες των λεωφορείων από τα αρχεία CSV και JSON | Όταν αλλάζεις στάση ή γραμμή |
| [easter.py](scripts/easter.py) | Υπολογίζει το Πάσχα και γράφει τους κλειστούς δρόμους κάθε χρονιάς | Όταν αλλάζει δρόμος ή ώρα |
| [catalog.py](scripts/catalog.py) | Γράφει τους πίνακες των δύο README από το `catalog.csv` | Όταν αλλάζεις τον κατάλογο |
| [check.py](scripts/check.py) | Ελέγχει ότι όλα τα αρχεία ανοίγουν και έχουν σωστά πεδία | Πριν από κάθε commit |
| [export.py](scripts/export.py) | Φτιάχνει ξανά τον φάκελο `packages/` | Όταν αλλάζει κάτι στο `data/` ή στο `closures/` |

Τα [geo.py](scripts/geo.py) και [schema.py](scripts/schema.py) δεν τρέχουν μόνα τους. Το πρώτο διαβάζει και γράφει γεωμετρίες, το δεύτερο έχει τα πεδία κάθε είδους.

Με Docker δεν χρειάζεται να εγκαταστήσεις Python. Αυτή η εντολή τρέχει τον έλεγχο και μετά το `export.py`:

```shell
docker compose run --rm gis
```

Για ένα συγκεκριμένο script:

```shell
docker compose run --rm gis python scripts/fetch.py
```

Χωρίς Docker, με Python 3.12:

```shell
pip install -r requirements.txt
python scripts/check.py
```

---

## ✅ Αυτόματος έλεγχος

Το GitHub τρέχει το [check.yml](.github/workflows/check.yml) σε κάθε push στο `main` και σε κάθε pull request. Σταματάει όταν βρει:

- όνομα αρχείου με κενά, κεφαλαία ή ελληνικά
- αρχείο που δεν ανοίγει, ή χάρτη πάνω από 10 MB
- χαλασμένο σχήμα, διπλό `ID` ή σημείο εκτός Κέρκυρας
- επίπεδο χωρίς γραμμή στον κατάλογο, ή επίπεδο του `packages/ready/` χωρίς υποχρεωτικό πεδίο
- πεδίο με προσωπικά δεδομένα
- `packages/`, χάρτες λεωφορείων, κλειστούς δρόμους ή README που δεν συμφωνούν με τα αρχικά αρχεία
- λάθος στα ίδια τα scripts

---

## 🤝 Συνεισφορά

Για λάθος, άνοιξε ένα [issue](../../issues).

Για να διορθώσεις ένα επίπεδο που υπάρχει, άλλαξε το αρχείο του στο `data/`, για παράδειγμα με το QGIS. Κράτησε το `ID` κάθε στοιχείου και συνέχισε από το βήμα 4. Μην τρέξεις το `convert.py`, γιατί ξαναγράφει τα πεδία.

Για στάσεις και γραμμές λεωφορείων, άλλαξε το αρχείο CSV ή JSON στο [data/transit/](data/transit/), τρέξε `python scripts/buses.py` και συνέχισε από το βήμα 4.

Για τους κλειστούς δρόμους του Πάσχα, άλλαξε τους δρόμους στο [closures/streets.geojson](closures/streets.geojson) ή τις ώρες στο [easter.py](scripts/easter.py). Μετά τρέξε `python scripts/easter.py` και συνέχισε από το βήμα 4.

Για νέο επίπεδο:

1. Κάνε εξαγωγή του επιπέδου σε CSV, KML ή GeoJSON. Μην το περάσεις από Excel, γιατί κόβει τα μεγάλα σχήματα.
2. Μετάτρεψέ το. Ο φάκελος ορίζει το είδος:
   ```shell
   python scripts/convert.py export.kml data/trails/my_new_paths.geojson
   ```
3. Πρόσθεσε μία γραμμή στο [data/catalog.csv](data/catalog.csv). Η στήλη `package` δέχεται `ready`, `reference` ή `none`. Η στήλη `source` δέχεται μόνο τις πηγές της λίστας `SOURCES` στο [catalog.py](scripts/catalog.py), οπότε μια νέα πηγή μπαίνει πρώτα εκεί.
4. Ενημέρωσε και έλεγξε:
   ```shell
   python scripts/catalog.py
   python scripts/export.py
   python scripts/check.py
   ```
5. Άνοιξε ένα pull request.

Όλα τα επίπεδα είναι σε **WGS 84** (`EPSG:4326`). Λίγες στήλες των δεδομένων του δήμου έχουν συντεταγμένες στο **ΕΓΣΑ87** (`EPSG:2100`).

---

## 📄 Άδεια

Κάθε επίπεδο έχει τη δική του άδεια, στη στήλη `licence` του [catalog.csv](data/catalog.csv). Οι αναφορές στις πηγές είναι στο [docs/data_sources.md](docs/data_sources.md).

- **Δική μου δουλειά:** [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) ή [CC0 1.0](LICENSE), όπως γράφει ο κατάλογος. Αν δημοσιεύσεις βάση δεδομένων που βγήκε από επίπεδο ODbL, πρέπει να μείνει ODbL. Εξαίρεση είναι τα δεδομένα των λεωφορείων, που προέρχονται από τις ιστοσελίδες των ΚΤΕΛ.
- **Δεδομένα του δήμου:** πολλά είναι CC BY 4.0. Όσα προέρχονται από την ΕΛΣΤΑΤ, όπως οι αριθμοί οδών και οι ταχυδρομικοί κώδικες, δεν έχουν σαφή άδεια. Ο κυρωμένος δασικός χάρτης, τα γεωτεμάχια και τα μνημεία είναι μόνο για μη εμπορική χρήση.
- **Δημόσιοι φορτιστές:** Υπουργείο Υποδομών και Μεταφορών, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.el).
- **Scripts:** [CC0 1.0](LICENSE).
