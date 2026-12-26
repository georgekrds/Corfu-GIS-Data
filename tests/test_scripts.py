"""Tests of the conversion, export and check scripts.

Usage: python -m unittest discover tests
"""

import io
import json
import sys
import tempfile
import unittest
import zipfile
from datetime import date
from pathlib import Path
from unittest import mock
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import geo
import shapefile
from catalog import Entry
from check import check_dataset, check_feature
from convert import convert, to_fields
from easter import closures, easter
from export import content, kml_document, rows, shapefile_zip, split_at_junctions
from fetch import attempt, municipal, value_of, with_ids
from shapely import from_wkt
from shapely.geometry import LineString, Point, Polygon

# 1. ΔΕΔΟΜΕΝΑ
SQUARE = Polygon([(19.9, 39.6), (19.9, 39.61), (19.91, 39.61), (19.91, 39.6)])


def entry(path: str, package: str = "ready") -> Entry:
    return Entry(path, "Title", "Τίτλος", "Own work", "CC0 1.0", package, "")


# 2. ΜΕΤΑΤΡΟΠΗ
class ConvertTest(unittest.TestCase):
    # 2.1 ΕΤΙΚΕΤΕΣ
    def test_tagged_steps_become_a_stair_path(self):
        props = to_fields("trails", {"@id": "way/1", "highway": "steps"})
        self.assertEqual(props["ROAD_TYPE"], "Pedestrian path")
        self.assertEqual(props["USAGE"], "Stairs")
        self.assertEqual(props["CAR_RESTR"], "DISALLOWED")
        self.assertEqual(props["tags"]["id"], "way/1")

    def test_tagged_road_attributes(self):
        tags = {"highway": "service", "oneway": "-1", "surface": "gravel"}
        props = to_fields("roads", tags | {"maxspeed": "30", "tunnel": "yes"})
        self.assertEqual(props["DIR"], "REVERSE")
        self.assertEqual(props["SURFACE"], "UNPAVED")
        self.assertEqual(props["SPEED_LM"], "30 km/h")
        self.assertEqual(props["ELEV"], "TUNNEL")

    # 2.2 ΣΤΗΛΕΣ
    def test_own_columns_win_over_tags(self):
        raw = {"TYPE": "trail", "NAME GREEK": "Γίδες", "NAME ENGLISH": "Gides"}
        props = to_fields("trails", raw | {"highway": "footway", "name": "other"})
        self.assertEqual(props["ROAD_TYPE"], "Trail")
        self.assertEqual(props["ST_NAME"], "Γίδες")
        self.assertEqual(props["ST_NAME_EN"], "Gides")

    # 2.3 ΣΧΗΜΑΤΑ
    def test_wrong_shapes_and_copies_are_reported(self):
        line = LineString([(19.9, 39.6), (19.91, 39.6)])
        features = [(line, {}), (line, {}), (SQUARE, {})]
        kept, skipped = convert("trails", "sample", features)
        self.assertEqual(len(kept), 1)
        self.assertEqual(skipped, {"duplicate": 1, "Polygon": 1})

    def test_broken_area_is_repaired(self):
        bow_tie = from_wkt("POLYGON ((0 0, 1 1, 1 0, 0 1, 0 0))")
        self.assertTrue(geo.settled(bow_tie).is_valid)

    # 2.4 CSV
    def test_row_without_geometry_stops_the_import(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "sample.csv"
            path.write_text("WKT,NAME\n,Αργυράδες\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "row 2"):
                geo.read(path)


# 3. ΕΞΑΓΩΓΗ
class ExportTest(unittest.TestCase):
    # 3.1 ΔΙΑΣΤΑΥΡΩΣΗ
    def test_roads_are_cut_where_they_meet(self):
        along = LineString([(0, 0), (1, 0), (2, 0)])
        across = LineString([(1, 1), (1, 0), (1, -1)])
        pieces = split_at_junctions([(along, {"ID": "A"}), (across, {"ID": "B"})])
        self.assertEqual([props["ID"] for _, props in pieces], ["A", "A", "B", "B"])

    # 3.2 SHAPEFILE
    def test_shapefile_keeps_greek_names_and_holes(self):
        hole = [(19.902, 39.602), (19.904, 39.602), (19.904, 39.604)]
        area = Polygon(SQUARE.exterior.coords, [hole])
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "sample.zip"
            shapefile_zip(target, ["NAME"], [(area, {"NAME": "Παλαιό Φρούριο"})])
            with zipfile.ZipFile(target) as archive:
                parts = {
                    name: io.BytesIO(archive.read(f"sample.{name}"))
                    for name in ("shp", "shx", "dbf")
                }
                self.assertEqual(archive.read("sample.cpg"), b"UTF-8")
                self.assertIn(b"WGS_1984", archive.read("sample.prj"))
        with shapefile.Reader(**parts) as reader:
            self.assertEqual(reader.record(0)["NAME"], "Παλαιό Φρούριο")
            self.assertEqual(len(reader.shape(0).__geo_interface__["coordinates"]), 2)

    def test_shapefile_is_the_same_on_another_day(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "sample.zip"
            shapefile_zip(target, ["NAME"], [(SQUARE, {"NAME": "A"})])
            first = content(target)
            with mock.patch("shapefile.date") as clock:
                clock.today.return_value = date(2031, 5, 6)
                shapefile_zip(target, ["NAME"], [(SQUARE, {"NAME": "A"})])
            self.assertEqual(content(target), first)

    def test_only_reference_layers_keep_extra_fields(self):
        path, props = "data/transit/sample.geojson", {"ID": "X", "PLATFORM": "4"}
        stop = [(Point(19.9, 39.6), props)]
        self.assertEqual(rows(entry(path, "reference"), stop)[0][1]["PLATFORM"], "4")
        self.assertNotIn("PLATFORM", rows(entry(path), stop)[0][1])

    # 3.3 KML
    def test_kml_has_flat_coordinates_and_exact_text(self):
        data = [(Point(19.9, 39.6), {"NAME": "A & B"})]
        root = ElementTree.fromstring(kml_document("sample", ["NAME"], data))
        self.assertEqual(root.findtext(".//{*}coordinates"), "19.9000000,39.6000000")
        self.assertEqual(root.findtext(".//{*}SimpleData"), "A & B")


# 4. ΕΛΕΓΧΟΣ
class CheckTest(unittest.TestCase):
    def problems(self, path, geom, props, package="ready"):
        return " ".join(check_feature(entry(path, package), geom, {"ID": "X"} | props))

    def test_good_feature_passes(self):
        path = "data/parks/sample.geojson"
        self.assertEqual(self.problems(path, SQUARE, {"TYPE": "Park"}), "")

    def test_common_mistakes_are_found(self):
        trail, park = "data/trails/sample.geojson", "data/parks/sample.geojson"
        athens = LineString([(23.7, 37.9), (23.8, 37.9)])
        self.assertIn("outside Corfu", self.problems(trail, athens, {}))
        self.assertIn("not allowed", self.problems(trail, SQUARE, {}))
        self.assertIn("fill in", self.problems(park, SQUARE, {}))
        private = {"TYPE": "Park", "parathrhseis": "text"}
        self.assertIn("personal data", self.problems(park, SQUARE, private))
        owner = {"TYPE": "Park", "NAME": "Κτήριο, Κέρκυρα, ιδ. Α. Βήτα"}
        self.assertIn("owner", self.problems(park, SQUARE, owner))

    def test_missing_and_repeated_ids_are_found(self):
        area = {"TYPE": "Park"}
        data = [(SQUARE, area), (SQUARE, area | {"ID": "X"}), (SQUARE, {"ID": "X"})]
        with mock.patch("geo.read", return_value=data):
            found = " ".join(check_dataset(entry("data/parks/sample.geojson")))
        self.assertIn("feature without ID", found)
        self.assertIn("X: ID used twice", found)


# 5. ΛΗΨΗ
class FetchTest(unittest.TestCase):
    # 5.1 ΤΙΜΕΣ
    def test_large_numbers_keep_their_digits(self):
        self.assertEqual(value_of(4370179.78564481), 4370179.79)
        self.assertEqual(value_of(0.123456789), 0.123457)

    # 5.2 ΤΑΥΤΟΤΗΤΕΣ
    def test_ids_stay_the_same_even_for_a_repeated_key(self):
        data = [(Point(19.9, 39.6), {"APN": "1"}), (Point(19.8, 39.7), {"APN": "1"})]
        first = with_ids("sample", "APN", data, [])
        again = with_ids("sample", "APN", data, first[::-1])
        ids = [[props["ID"] for _, props in layer] for layer in (first, again)]
        self.assertEqual(ids[0], ids[1])
        self.assertEqual(len(set(ids[0])), 2)

    # 5.3 ΣΦΑΛΜΑΤΑ
    def test_an_empty_table_stops_the_layer(self):
        with (
            mock.patch("fetch.download", return_value=b'{"features": []}'),
            self.assertRaisesRegex(ValueError, "no shapes"),
        ):
            list(municipal("municipal/protected_places"))

    def test_a_broken_shape_fails_only_its_layer(self):
        line = {"type": "LineString", "coordinates": [[19.9, 39.6]]}
        reply = json.dumps({"features": [{"properties": {}, "geometry": line}]})
        with mock.patch("fetch.download", return_value=reply.encode()):
            self.assertFalse(attempt("municipal/geological_faults")[0])

    def test_a_damaged_file_fails_only_its_layer(self):
        with mock.patch("fetch.download", return_value=b"not a zip"):
            done, text = attempt("charging/public_chargers")
        self.assertFalse(done)
        self.assertIn("FAILED", text)


# 6. ΕΓΓΡΑΦΗ
class WriteTest(unittest.TestCase):
    def test_a_failed_write_keeps_the_old_layer(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder) / "sample"
            old = geo.write_layer(base, [(SQUARE, {"ID": "X"})])
            before = old.read_bytes()
            with (
                mock.patch("geo.write_lines", side_effect=OSError),
                self.assertRaises(OSError),
            ):
                geo.write_layer(base, [(SQUARE, {"ID": "Y"})])
            self.assertEqual(old.read_bytes(), before)

    def test_a_failed_move_keeps_the_old_layer(self):
        move = Path.rename

        def locked(path, target):
            if "new" in path.parts:
                raise PermissionError
            return move(path, target)

        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder) / "sample"
            old = geo.write_layer(base, [(SQUARE, {"ID": "X"})])
            before = old.read_bytes()
            with (
                mock.patch.object(Path, "rename", locked),
                self.assertRaises(PermissionError),
            ):
                geo.write_layer(base, [(SQUARE, {"ID": "Y"})])
            self.assertEqual(old.read_bytes(), before)

    def test_a_large_layer_becomes_parts_and_back(self):
        with tempfile.TemporaryDirectory() as folder:
            base = Path(folder) / "sample"
            data = [(Point(19.9, 39.6 + n / 100), {"ID": str(n)}) for n in range(9)]
            with mock.patch("geo.PART_BYTES", 500):
                large = geo.write_layer(base, data)
            self.assertEqual(large, base)
            ids = [props["ID"] for _, props in geo.read(large)]
            self.assertEqual(ids, [str(n) for n in reversed(range(9))])
            small = geo.write_layer(base, data[:1])
            self.assertEqual([small], list(Path(folder).iterdir()))


# 7. ΠΑΣΧΑ
class EasterTest(unittest.TestCase):
    def test_dates_follow_orthodox_easter(self):
        known = {
            2024: date(2024, 5, 5),
            2025: date(2025, 4, 20),
            2026: date(2026, 4, 12),
            2027: date(2027, 5, 2),
        }
        self.assertEqual({year: easter(year) for year in known}, known)
        self.assertTrue(all(easter(year).weekday() == 6 for year in range(2024, 2100)))

    def test_hours_match_the_closures_of_2026(self):
        with mock.patch("geo.read", return_value=[(LineString([(0, 0), (1, 0)]), {})]):
            holy_week = [props for _, props in closures(2026, "holy_week")]
            palm_sunday = [props for _, props in closures(2026, "palm_sunday")]
        times = [(item["START_TIME"], item["END_TIME"]) for item in holy_week]
        expected = [
            ("2026-04-09T18:00:00+03:00", "2026-04-10T00:00:00+03:00"),
            ("2026-04-10T14:00:00+03:00", "2026-04-11T00:00:00+03:00"),
            ("2026-04-11T07:00:00+03:00", "2026-04-11T14:00:00+03:00"),
            ("2026-04-11T19:00:00+03:00", "2026-04-12T00:00:00+03:00"),
        ]
        self.assertEqual(times, expected)
        self.assertEqual(palm_sunday[0]["START_TIME"], "2026-04-05T06:00:00+03:00")
        self.assertEqual(palm_sunday[0]["END_TIME"], "2026-04-05T15:00:00+03:00")


if __name__ == "__main__":
    unittest.main()
