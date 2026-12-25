# Public transport of Corfu

| File | What it holds |
| :--- | :--- |
| `city_bus_stops.csv` | Stops of the city bus, Αστικό ΚΤΕΛ Κέρκυρας |
| `intercity_bus_stops.csv` | Stops of the intercity bus, Υπεραστικό ΚΤΕΛ Κέρκυρας |
| `intercity_bus_lines.json` | Lines of the intercity bus with the stops of every route |
| `intercity_bus_station.geojson` | Building of the intercity bus station |
| `intercity_bus_platforms.geojson` | Platforms of the station and the lines that leave from each |

## Stop tables

| Column | Meaning |
| :--- | :--- |
| `ID` | Stop code of the bus company |
| `EN_NAME` | Name in English |
| `GR_NAME` | Name in Greek |
| `LINES` | Lines that serve the stop, only in the intercity table |
| `LAT`, `LONG` | Coordinates in WGS 84 |

## Lines file

The file has three levels: the line code, the name of the route, and the details of the route.

```json
{
  "A1": {
    "A1_Corfu  Agios Stefanos (via Rekini)": {
      "direction": "Corfu -> Agios Stefanos",
      "stops": [
        {
          "stopId": "S000",
          "name_en": "Green Buses Station",
          "name_gr": "Σταθμός Υπεραστικού ΚΤΕΛ",
          "lat": 39.615962272858,
          "lng": 19.912009202807
        }
      ]
    }
  }
}
```

Every `stopId` exists in `intercity_bus_stops.csv`.

## Links

- [Astiko KTEL](https://astikoktelkerkyras.gr/en), with [all stops on a map](https://corfu.citybus.gr/en/stops/) and [live departures of a stop](https://corfu.citybus.gr/en/stops/live/201)
- [Yperastiko KTEL](https://ktelkerkyras.gr/en)
