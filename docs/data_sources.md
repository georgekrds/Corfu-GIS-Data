# Data sources and licences

This page lists who made each group of layers and how to credit them. [data/catalog.csv](../data/catalog.csv) gives the source and the licence of every single layer.

## Municipality of Corfu

The layers come from the open data portal [OpenDataCorfu.gr](https://opendatacorfu.gr) of the Δήμος Κέρκυρας. They were converted to WGS 84 and to new file formats. Some layers belong to other bodies:

| Layer | Owner | Licence or terms |
| :--- | :--- | :--- |
| Listed monuments, archaeological sites | © Εθνικό Αρχείο Μνημείων, Υπουργείο Πολιτισμού | [Non-profit use only](https://www.arxaiologikoktimatologio.gov.gr/terms-of-use) |
| Municipal communities, place names | ELSTAT | Not clear. The municipality marks them as CC0, and the [ELSTAT policy](https://www.statistics.gr/documents/20181/1412103/Copyright_Reuse_Policy_GR.pdf/98190155-becf-45d1-9366-a157d44af50b) allows reuse with credit. The [ELSTAT order form](https://www.statistics.gr/el/cartographic-department) for digital maps does not let the buyer pass them on. |
| Antennas | ΕΕΤΤ | [Reuse with credit](https://www.eett.gr/oroi-chrisis/) |
| Natura 2000 sites, wildlife refuges | European Environment Agency, ΥΠΕΝ | CC BY 4.0 |
| Water abstraction points | ΥΠΕΝ, national register ΕΜΣΥ | CC BY 4.0 |
| Forest map amendment 2022, quarries | ΥΠΕΝ | CC BY 4.0 |
| Forest map (ratified), land parcels | Hellenic Cadastre | CC BY-NC, non-commercial use only |
| Monument areas, protected places | Υπουργείο Πολιτισμού, Αρχαιολογικό Κτηματολόγιο | CC BY-NC, non-commercial use only |
| House numbers, city blocks, postal codes, population | ELSTAT | Not clear, as above |
| Air emissions | ΥΠΕΝ | The portal states no licence |
| Optical fibre routes | Δήμος Κέρκυρας | CC BY-SA |
| Outdoor advertising, elderly care centres, hillshade | Δήμος Κέρκυρας | CC BY 4.0 |
| Orthophoto tile index | Δήμος Κέρκυρας | PDDL 1.0 (public domain) |
| Fire hydrants, geological map, geological faults | Δήμος Κέρκυρας | Free reuse. The municipality confirmed it to the repository owner in December 2026. |
| Schools, nurseries, service centres, street lights, bins, contours | Δήμος Κέρκυρας | CC BY 4.0 or CC0 |

`python scripts/fetch.py` downloads these layers again: all of [data/municipal/](../data/municipal/), the house numbers, postal codes, land parcels, schools, nurseries, and Natura 2000 sites. Most files in `data/municipal/` keep the field names of the portal. The fire hydrants have new names, and the monument, protected place, and emission layers have an extra `TYPE` field. The hydrant notes of the portal name private houses, so they are left out. In December 2026 the download links of four datasets did not work: settlement borders, power supplies, street lights of 2019, and the 1:1000 sheet index. The portal offers the orthophotos only as a map service. Its temperature and rainfall files are grey pictures without values, so they are not here.

## Public charging stations

[public_chargers.geojson](../data/charging/public_chargers.geojson) comes from the public register Μ.Υ.Φ.Α.Η. of the Ministry of Infrastructure and Transport, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [dataset page](https://data.gov.gr/dataset/dimosios-prosvasima-simeia-fortisis) says that the register changes every day. The operators enter the data themselves.

## Forest map codes

Each area of the two forest maps has a two-letter code in `kathgordx`:

| Code | Old aerial photos | Recent aerial photos |
| :--- | :--- | :--- |
| ΔΔ | Forest | Forest |
| ΔΑ | Forest | Other use |
| ΑΔ | Other use | Forest |
| ΑΑ | Other use | Other use |

Three codes come from final official decisions: ΠΔ is forest, ΠΧ is grassland, and ΠΑ is neither.

## Own work

The layers marked "Own work" in the catalog are the work of the repository owner. The `licence` column says whether a layer is under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) or [CC0 1.0](../LICENSE). The scripts are under CC0 1.0.

## Bus companies

The repository owner compiled the bus stops and lines from the public websites of [Astiko KTEL](https://astikoktelkerkyras.gr/en) and [Yperastiko KTEL](https://ktelkerkyras.gr/en). Neither website states a licence for the data.

## Easter road closures

The repository owner drew the streets of [closures/](../closures/). The streets and the hours come from the [announcements of the Hellenic Police](https://www.astynomia.gr/typos-kai-m-m-e/anakoinoseis-g-e-d-ionion-nison/anakoinoseis-grafeiou-enimerosis-dimosiografon-ionion-nison-2026/).

## Reference maps

[orienteering_map_corfu_1-50000_gys_2016.pdf](maps/orienteering_map_corfu_1-50000_gys_2016.pdf) shows the whole island with place names. It is here only for reference, and the licences of this repository do not cover it. ENVECO made it in July 2016 for the Hellenic Republic Asset Development Fund, on a base map of the Hellenic Military Geographical Service.

[corfu_municipal_tourist_board_map_hq.pdf](maps/corfu_municipal_tourist_board_map_hq.pdf) is a map of the Corfu Municipal Tourist Board. It is here only for reference too, and the licences of this repository do not cover it.

## Picture

The small island at the top of the README is a [drawing](https://www.vecteezy.com/png/30933668-doodle-freehand-drawing-of-corfu-island-map) by Tananuphong Kummaru, from Vecteezy, under its free licence.

## Layers to use with care

- **National road 23.** Many maps show the road from Corfu to Lefkimmi as EO23. The official lists of 1963 and 1995 (ΦΕΚ Β 319/1963, ΦΕΚ Β 735/1995) name only roads 24 and 25 on Corfu. By law the road is provincial road 4 (ΦΕΚ Β 293/1995), which is `2204` in the provincial layer.
- **Natura 2000 sites.** This is version 30 of the national list. The site of Paxoi is left out.
- **Schools.** The municipality places two schools in the sea: Γυμν. Φαιάκων and Δημ. Μαθρακίου.
- **Long texts.** A Shapefile holds up to 254 bytes in a field, about 127 Greek letters. The longer descriptions of the geological map and of the outdoor advertising are cut there. The GeoJSON files have the full text.
- **Forest map amendment 2022.** This version was open to objections. Use the ratified map instead.
- **Municipal communities.** ELSTAT drew these borders for the census. They are not proof of an administrative border.
- **Unknown sources.** Nobody has found the author of the waymarked trails. The public Wi-Fi list and the district borders of 2009 came from the website of the municipality, which no longer lists them, so their licence is unknown.
