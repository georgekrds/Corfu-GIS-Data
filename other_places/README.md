# Layers outside Corfu

Each place has its own folder. Inside it, the folders have the same names as in [data/](../data/), so the same scripts work.

| Place | Layers |
| :--- | :--- |
| `athens/` | Lycabettus funicular: line and stations |
| `greece/` | Public Wi-Fi spots, and the borders of the municipal districts in 2009 |

To add a layer of another city, name the city and the data type in the path:

```shell
python scripts/convert.py export.kml other_places/patras/trails/castle_paths.geojson
```

Then add a row for it to [data/catalog.csv](../data/catalog.csv).
