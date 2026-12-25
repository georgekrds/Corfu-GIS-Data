"""Tests of the conversion, export and check scripts.

Usage: python -m unittest discover tests
"""

import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from xml.etree import ElementTree

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import geo
import shapefile
from catalog import Entry
from check import check_feature
from convert import convert, to_google
from export import kml_document, shapefile_zip, split_at_junctions
from shapely import from_wkt
from shapely.geometry import LineString, Point, Polygon

# 1. ΔΕΔΟΜΕΝΑ
SQUARE = Polygon([(19.9, 39.6), (19.9, 39.61), (19.91, 39.61), (19.91, 39.6)])


def entry(path: str, google: str = "check rights") -> Entry:
    return Entry(path, "Title", "Τίτλος", "Own work", "CC0 1.0", google, "")


# 2. ΜΕΤΑΤΡΟΠΗ
class ConvertTest(unittest.TestCase):
    # 2.1 OSM
    def test_osm_steps_become_a_stair_path(self):
        props = to_google("trails", {"@id": "way/1", "highway": "steps"})
        self.assertEqual(props["ROAD_TYPE"], "Pedestrian path")
        self.assertEqual(props["USAGE"], "Stairs")
        self.assertEqual(props["CAR_RESTR"], "DISALLOWED")
        self.assertEqual(props["osm"]["id"], "way/1")

    def test_osm_road_attributes(self):
        tags = {"highway": "service", "oneway": "-1", "surface": "gravel"}
        props = to_google("roads", tags | {"maxspeed": "30", "tunnel": "yes"})
        self.assertEqual(props["DIR"], "REVERSE")
        self.assertEqual(props["SURFACE"], "UNPAVED")
        self.assertEqual(props["SPEED_LM"], "30 km/h")
        self.assertEqual(props["ELEV"], "TUNNEL")

    # 2.2 ΣΤΗΛΕΣ
    def test_own_columns_win_over_osm_tags(self):
        raw = {"TYPE": "trail", "NAME GREEK": "Γίδες", "NAME ENGLISH": "Gides"}
        props = to_google("trails", raw | {"highway": "footway", "name": "other"})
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

    # 3.3 KML
    def test_kml_has_flat_coordinates_and_exact_text(self):
        data = [(Point(19.9, 39.6), {"NAME": "A & B"})]
        root = ElementTree.fromstring(kml_document("sample", ["NAME"], data))
        self.assertEqual(root.findtext(".//{*}coordinates"), "19.9000000,39.6000000")
        self.assertEqual(root.findtext(".//{*}SimpleData"), "A & B")


# 4. ΕΛΕΓΧΟΣ
class CheckTest(unittest.TestCase):
    def problems(self, path, geom, props, google="check rights"):
        return " ".join(check_feature(entry(path, google), geom, {"ID": "X"} | props))

    def test_good_feature_passes(self):
        path = "data/parks/sample.geojson"
        self.assertEqual(self.problems(path, SQUARE, {"TYPE": "Park"}), "")

    def test_common_mistakes_are_found(self):
        trail, park = "data/trails/sample.geojson", "data/parks/sample.geojson"
        athens = LineString([(23.7, 37.9), (23.8, 37.9)])
        self.assertIn("outside Corfu", self.problems(trail, athens, {}))
        self.assertIn("not allowed", self.problems(trail, SQUARE, {}))
        self.assertIn("Google needs", self.problems(park, SQUARE, {}))
        private = {"TYPE": "Park", "parathrhseis": "text"}
        self.assertIn("personal data", self.problems(park, SQUARE, private))


if __name__ == "__main__":
    unittest.main()
