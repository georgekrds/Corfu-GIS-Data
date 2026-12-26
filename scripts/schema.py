"""Layer types, one per folder of data/, and the road closures."""

import re
from dataclasses import dataclass, field

# 1. ΟΡΙΑ
CORFU_BOX = (19.30, 39.10, 20.30, 39.95)
MAX_FILE_MB = 100
WARN_FILE_MB = 50


# 2. ΜΟΝΤΕΛΟ
@dataclass(frozen=True)
class Kind:
    title: str
    title_el: str
    shapes: tuple[str, ...]
    fields: tuple[str, ...] = ()
    required: tuple[str, ...] = ()
    allowed: dict[str, tuple[str, ...]] = field(default_factory=dict)


# 3. ΠΕΔΙΑ
# 3.1 ΔΙΕΥΘΥΝΣΗ
ADDRESS = (
    "FULL_AD",
    "ST_NUM",
    "ST_NAME",
    "NEIGHBH",
    "LOCALITY",
    "ADMIN",
    "POSTAL",
    "CNTRY",
)

# 3.2 ΔΡΟΜΟΙ
ROAD_FIELDS = (
    "ST_NAME",
    "ST_NAME_EN",
    "ST_NM_A1",
    "ST_NM_A2",
    "RT_Name",
    "NEIGHBH",
    "CITY",
    "ADMIN",
    "POSTAL",
    "SURFACE",
    "DIR",
    "ELEV",
    "SPEED_LM",
    "CAR_RESTR",
    "BIKE_RESTR",
    "PED_FAC",
    "PRIVATE_RESTR",
    "UNDER_CONST",
    "CON_START_TIME",
    "CON_END_TIME",
    "USAGE",
    "ROAD_TYPE",
    "REMOVAL",
    "ID",
)
ROAD_ALLOWED = {
    "SURFACE": ("PAVED", "UNPAVED"),
    "DIR": ("BI-DIRECTIONAL", "FORWARD", "REVERSE"),
    "ELEV": ("BRIDGE", "TUNNEL", "OVERPASS", "UNDERPASS"),
    "CAR_RESTR": ("ALLOWED", "DISALLOWED"),
    "BIKE_RESTR": ("ALLOWED", "DISALLOWED"),
    "PED_FAC": ("TRAIL", "WALKING_PATH", "SIDEWALK", "DISALLOWED"),
    "PRIVATE_RESTR": ("PRIVATE", "RESTRICTED ACCESS", "PUBLIC"),
}

# 4. ΤΥΠΟΙ
KINDS = {
    "addresses": Kind(
        title="Address points",
        title_el="Διευθύνσεις",
        shapes=("Point",),
        fields=(*ADDRESS, "LAT", "LON", "ID"),
        required=("ST_NUM", "ST_NAME", "LOCALITY", "POSTAL"),
    ),
    "bicycle": Kind(
        title="Bicycle facilities",
        title_el="Ποδηλατόδρομοι",
        shapes=("LineString",),
        fields=(
            "BIKE_FACILITY_CATEGORY",
            "BIKE_FACILITY_TYPE",
            "BIKE_SAFETY",
            "ST_NAME",
            "ST_NAME_EN",
            "RT_Name",
            "BIKE_RT",
            "CITY",
            "ADMIN",
            "POSTAL",
            "SURFACE",
            "CAR_RESTR",
            "PED_RESTR",
            "BIKE_DIR",
            "ID",
        ),
        required=("BIKE_FACILITY_CATEGORY",),
        allowed={
            "BIKE_FACILITY_CATEGORY": ("BIKE TRAIL", "BIKE LANE", "SHARED ROAD SIGNED"),
            "BIKE_FACILITY_TYPE": (
                "BIKE TRAIL",
                "ROADSIDE SEPARATED BIKE PATH",
                "ROADSIDE BIKE FRIENDLY PEDESTRIAN PATH",
                "ROADSIDE PEDESTRIAN PATH",
                "PROTECTED BIKE LANE",
                "BIKE LANE",
                "NEIGHBORHOOD BIKEWAY",
                "SHARED ROAD SIGNED",
                "DISALLOWED",
            ),
            "SURFACE": ("PAVED", "UNPAVED"),
            "CAR_RESTR": ("ALLOWED", "DISALLOWED"),
            "PED_RESTR": ("ALLOWED", "DISALLOWED"),
            "BIKE_DIR": ("BI-DIRECTIONAL", "FORWARD", "REVERSE"),
        },
    ),
    "boundaries": Kind(
        title="Political and postal boundaries",
        title_el="Διοικητικά και ταχυδρομικά όρια",
        shapes=("Polygon", "Point"),
        fields=("NAME_EN", "NAME_EL", "TYPE", "ID"),
        required=("NAME_EN", "NAME_EL", "TYPE"),
    ),
    "buildings": Kind(
        title="Building footprints",
        title_el="Κτίρια",
        shapes=("Polygon",),
        fields=("NAME", "NAME_EN", "TYPE", "CATEG", "LAT", "LONG", *ADDRESS, "ID"),
        allowed={"TYPE": ("Building", "Footprint", "Property Boundaries", "Parcel")},
    ),
    "charging": Kind(
        title="Public charging stations for electric vehicles",
        title_el="Δημόσιοι φορτιστές ηλεκτρικών οχημάτων",
        shapes=("Point",),
        fields=(
            "NAME",
            "TYPE",
            "OPERATOR",
            "LAT",
            "LONG",
            *ADDRESS,
            "POINTS",
            "CONNECTORS",
            "MAX_KW",
            "OPEN_24_7",
            "STATION_ID",
            "ID",
        ),
        required=("NAME", "TYPE", "OPERATOR", "STATION_ID"),
    ),
    "closures": Kind(
        title="Road closures",
        title_el="Κλειστοί δρόμοι",
        shapes=("LineString",),
        fields=(
            "TYPE",
            "DIRECTION",
            "START_TIME",
            "END_TIME",
            "ROAD_NAME",
            "DESCRIPTION",
            "SOURCE",
            "ID",
        ),
        required=("TYPE", "DIRECTION", "START_TIME", "END_TIME"),
        allowed={
            "TYPE": (
                "INCIDENT_ROAD_CLOSED",
                "INCIDENT_LANE_CLOSURE",
                "INCIDENT_CONSTRUCTION",
            ),
            "DIRECTION": ("BOTH_DIRECTIONS", "ONE_DIRECTION"),
        },
    ),
    "parcels": Kind(
        title="Land parcels",
        title_el="Γεωτεμάχια",
        shapes=("Polygon",),
        fields=("APN", "TYPE", "AREA_M2", "ID"),
        required=("APN", "TYPE"),
        allowed={"TYPE": ("Parcel",)},
    ),
    "parking": Kind(
        title="Parking features",
        title_el="Χώροι στάθμευσης",
        shapes=("Polygon",),
        fields=("TYPE", "NAME", "NAME_EN", "ATTR", "LAT", "LONG", "ID"),
        required=("TYPE",),
        allowed={"TYPE": ("Lot", "Garage", "Disabled accessible parking lot")},
    ),
    "parks": Kind(
        title="Parks and protected areas",
        title_el="Πάρκα και προστατευόμενες περιοχές",
        shapes=("Polygon",),
        fields=("TYPE", "NAME", "NAME_EN", "ID"),
        required=("TYPE",),
    ),
    "poi": Kind(
        title="Points of interest",
        title_el="Σημεία ενδιαφέροντος",
        shapes=("Point",),
        fields=(
            "NAME",
            "NAME_EN",
            "TYPE",
            "LAT",
            "LONG",
            *ADDRESS,
            "PHONE",
            "WEBSITE",
            "ID",
        ),
        required=("NAME", "TYPE"),
    ),
    "roads": Kind(
        title="Roads",
        title_el="Δρόμοι",
        shapes=("LineString",),
        fields=ROAD_FIELDS,
        allowed=ROAD_ALLOWED,
    ),
    "trails": Kind(
        title="Trails and pedestrian paths",
        title_el="Μονοπάτια και πεζόδρομοι",
        shapes=("LineString",),
        fields=ROAD_FIELDS,
        allowed=ROAD_ALLOWED,
    ),
    "transit": Kind(
        title="Bus stops, lines, and stations",
        title_el="Στάσεις, γραμμές και σταθμοί λεωφορείων",
        shapes=("Polygon", "Point", "LineString"),
        fields=(
            "STN_NAME",
            "STN_NAME_E",
            "LAT",
            "LONG",
            "AGENCY",
            "STN_TYPE",
            "LINE",
            "ROUTE",
            "DIRECTION",
            "STOPS",
            "ID",
        ),
        required=("STN_NAME", "AGENCY"),
    ),
    "water": Kind(
        title="Water bodies",
        title_el="Νερά",
        shapes=("Polygon", "LineString"),
        fields=("TYPE", "NAME", "NAME_EN", "ID"),
        required=("TYPE",),
    ),
    "municipal": Kind(
        title="Open data of the municipality",
        title_el="Ανοικτά δεδομένα του δήμου",
        shapes=("Point", "LineString", "Polygon"),
    ),
    "other": Kind(
        title="Other layers",
        title_el="Άλλα επίπεδα",
        shapes=("Point", "LineString", "Polygon"),
    ),
}

# 5. DBF
DBF_NAMES = {
    "BIKE_FACILITY_CATEGORY": "BIKE_CATEG",
    "BIKE_FACILITY_TYPE": "BIKE_TYPE",
    "BIKE_SAFETY": "BIKE_SAFE",
    "CON_START_TIME": "CON_START",
    "CON_END_TIME": "CON_END",
    "PRIVATE_RESTR": "PRIV_RESTR",
    "UNDER_CONST": "UND_CONST",
}

# 6. ΑΠΟΡΡΗΤΟ
PRIVATE_FIELDS = (
    "ypef_apografhs",
    "ar_paroxhs_deh",
    "ar_prwt_sy",
    "hmer_prwt_sy",
    "parathrhseis",
    "create_user",
    "created_user",
    "update_user",
    "last_edited_user",
)
OWNER = re.compile(
    r"(?:,?\s*φερ[οό]μ[εέ]νης\s+ιδιοκτ|,\s*ιδ\.\s).*", re.IGNORECASE | re.DOTALL
)
