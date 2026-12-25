# Upload a layer to Google Maps Content Partners

This guide takes one layer from this repository to the [Maps Content Partners](https://partnerdash.google.com/apps/basemap/welcome) portal. The rules come from Google's [content requirements](https://support.google.com/mapcontentpartners/answer/144284), as published on 11 November 2026.

## Check your rights

Google asks you to confirm that you hold every right to the data, and you cannot take an upload back. See the [terms of service page](https://support.google.com/mapcontentpartners/answer/11974690) and the [full terms](https://support.google.com/mapcontentpartners/answer/11999056).

| Source of the layer | Can you upload it? |
| :--- | :--- |
| Own work | Yes. |
| OpenStreetMap | Only objects that you surveyed and drew yourself. The [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/) does not let you pass on the work of other mappers under Google's terms. |
| Municipality of Corfu | Ask the municipality to upload the layer, or to give you written permission. |
| Unknown | No, until you find the author. |

Changes in My Maps do not change the source. A path that you exported from OpenStreetMap and then moved by a few metres is still OpenStreetMap data. Correct such a layer in QGIS, because a file that you import into My Maps goes to Google.

If you already uploaded OpenStreetMap data, stop the updates and tell Google in the comments of that dataset.

## Build the files

1. Run the export:
   ```shell
   docker compose run --rm gis
   ```
2. Open `google_ready/`. It has two folders:
   - `upload/` holds your own work.
   - `check_rights_first/` holds everything else.

Each layer has a `.zip` file with a Shapefile and a `.kml` file. The KML file also opens in Google Earth and My Maps.

## Upload the layer

1. Open the layer in QGIS or Google Earth and look at it over a satellite image.
2. Sign in to the [partner portal](https://partnerdash.google.com/apps/basemap/welcome).
3. Upload the `.zip` file.
4. Choose the data type from the table below.
5. In the description, write that `NAME` and `ST_NAME` are in Greek and that the fields ending in `_EN` are in English.
6. If the layer updates an earlier upload, say so in the description.

## Data types and fields

The folder of a layer sets its Google data type. `scripts/schema.py` holds the full field list.

| Folder | Google data type | Shapes | Required fields |
| :--- | :--- | :--- | :--- |
| `bicycle` | Bicycle facilities | lines | `BIKE_FACILITY_CATEGORY` |
| `boundaries` | Political boundaries | areas, points | `NAME_EN`, `NAME_EL`, `TYPE` |
| `buildings` | Building footprints | areas | none |
| `closures` | Road closures | lines | `TYPE`, `DIRECTION`, `START_TIME`, `END_TIME` |
| `parking` | Parking features | areas | `TYPE` |
| `parks` | Parks and protected areas | areas | `TYPE` |
| `poi` | Points of interest | points | `NAME`, `TYPE` |
| `roads`, `trails` | Roads, trails, and pedestrian paths | lines | none |
| `transit` | Transit station footprints | areas, points | `STN_NAME`, `AGENCY` |
| `water` | Water bodies | areas, lines | `TYPE` |
| `other` | Not accepted | any | none |

The export adds the coordinates, the region, and the country. It also cuts roads and paths where they meet, because Google wants one segment between two junctions. It only knows the junctions inside the same layer, so the national and provincial roads are not cut at every local road.

A Shapefile allows 10 characters in a field name. The export shortens the longer names, for example `PRIVATE_RESTR` to `PRIV_RESTR`. The KML file keeps the full names.

## What Google does not take

- **Bus stops and bus lines.** They reach Google Maps through [Google Transit](https://support.google.com/transitpartners/answer/1111471), and the bus company must send them with its timetable.
- **Boundaries.** Google accepts them only from a government.
- **Small green plots, single parking spaces, and 3D buildings.**

## Road closures for the next Easter

1. Copy `data/closures/holy_week_2024.geojson` to a new file.
2. Change `START_TIME` and `END_TIME` of every closure.
3. Add the new file to `data/catalog.csv` with the value `yes` or `check rights` in the `google` column.
4. Run the export. It writes a GeoJSON file in the format that Google asks for.
