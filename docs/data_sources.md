# Data sources and licences

This page lists who made each group of layers and how to credit them. [data/catalog.csv](../data/catalog.csv) gives the source and the licence of every single layer.

## OpenStreetMap

Contains data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/).

- The exports come from [overpass-turbo](https://overpass-turbo.eu) and date from November 2023 to April 2024.
- Most layers in `data/` start from such an export. The `osm` field keeps the original object ID and tags.
- If you share a changed copy, you must keep the credit and the same licence.

## Municipality of Corfu

The layers come from the open data portal [OpenDataCorfu.gr](https://opendatacorfu.gr) of the Δήμος Κέρκυρας. They were converted to WGS 84 and to new file formats. Some layers belong to other bodies:

| Layer | Owner | Licence or terms |
| :--- | :--- | :--- |
| Listed monuments, archaeological sites | © Εθνικό Αρχείο Μνημείων, Υπουργείο Πολιτισμού | [Non-profit use only](https://www.arxaiologikoktimatologio.gov.gr/terms-of-use) |
| Municipal communities, place names | ELSTAT | Not clear. The municipality marks them as CC0, and the [ELSTAT policy](https://www.statistics.gr/documents/20181/1412103/Copyright_Reuse_Policy_GR.pdf/98190155-becf-45d1-9366-a157d44af50b) allows reuse with credit. The [ELSTAT order form](https://www.statistics.gr/el/cartographic-department) for digital maps does not let the buyer pass them on. |
| Antennas | ΕΕΤΤ | [Reuse with credit](https://www.eett.gr/oroi-chrisis/) |
| Natura 2000 sites, wildlife refuges | European Environment Agency, ΥΠΕΝ | CC BY 4.0 |
| Water abstraction points | ΥΠΕΝ, national register ΕΜΣΥ | CC BY 4.0 |
| Forest map 2021 | ΥΠΕΝ | CC BY 4.0 |
| Schools, service centres, street lights, bins, contours | Δήμος Κέρκυρας | CC BY 4.0 or CC0 |

## Own work

The map corrections, the pedestrian streets of the Old Town, the bays and straits, the bus station, the place names of squares and bays, and the scripts are original work. They are under [CC0 1.0](../LICENSE).

## Bus companies

The bus stops and lines come from the public websites of [Astiko KTEL](https://astikoktelkerkyras.gr/en) and [Yperastiko KTEL](https://ktelkerkyras.gr/en). Neither website states a licence for the data.

## Documents of third parties

These files are here for reference. The licences of this repository do not cover them.

- `docs/airport/`: slides from the stakeholders event of Fraport Greece in Corfu, 2 May 2017. © Fraport Greece.
- `docs/maps/orientation_map_2016.pdf` and `docs/maps/protected_areas_map_2016.pdf`: maps 1 and 4 of the environmental study for "Castello Bibelli". They were made by ENVECO for the Hellenic Republic Asset Development Fund in July 2016, on a base map of the Hellenic Military Geographical Service.
- `examples/google_samples/`: sample files from Google Maps Content Partners.
- The small island at the top of the README: [drawing](https://www.vecteezy.com/png/30933668-doodle-freehand-drawing-of-corfu-island-map) by Tananuphong Kummaru, from Vecteezy, under its free licence.

## Layers to use with care

- **National road 23.** Many maps show the road from Corfu to Lefkimmi as EO23. The official lists of 1963 and 1995 (ΦΕΚ Β 319/1963, ΦΕΚ Β 735/1995) name only roads 24 and 25 on Corfu. By law the road is provincial road 4 (ΦΕΚ Β 293/1995), which is `2204` in the provincial layer.
- **Natura 2000 sites.** This is the release of October 2012. The [Hellenic Cadastre](https://data.gov.gr) publishes a newer one.
- **Forest map 2021.** This is the draft that was open to objections, not the ratified map.
- **Municipal communities.** ELSTAT drew these borders for the census. They are not proof of an administrative border.
- **raw/google_directions.** Google Maps drew these three lines as driving routes. They are not open data.
- **Unknown sources.** Nobody has found the author of the waymarked trails, the public Wi-Fi list, and the district borders of 2009.
