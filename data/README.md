# Clean layers of Corfu

Each file is one layer. Each folder is one [Google data type](../docs/google_upload.md#data-types-and-fields). [catalog.csv](catalog.csv) lists every layer with its title, source, and licence.

## Fields

- Fields in capital letters, such as `ST_NAME` or `SURFACE`, follow Google's names. `NAME` is in Greek and `NAME_EN` is in English.
- `ID` identifies a shape. Keep it when you edit the shape.
- `osm` keeps the ID and the tags of the OpenStreetMap object.
- Municipal layers also keep the field names of the municipality.

## Credit

Contains data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), available under the [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/). [docs/data_sources.md](../docs/data_sources.md) lists the other sources.
