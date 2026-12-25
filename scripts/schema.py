"""Google Maps Content Partners data types, one per folder of data/."""

from dataclasses import dataclass, field

# 1. ΠΗΓΗ
SPEC_URL = "https://support.google.com/mapcontentpartners/answer/144284"

# 2. ΟΡΙΑ
CORFU_BOX = (19.30, 39.10, 20.30, 39.95)
MAX_FILE_MB = 100
WARN_FILE_MB = 50


# 3. ΜΟΝΤΕΛΟ
@dataclass(frozen=True)
class Kind:
    title: str
    shapes: tuple[str, ...]
    fields: tuple[str, ...] = ()
    required: tuple[str, ...] = ()
    allowed: dict[str, tuple[str, ...]] = field(default_factory=dict)


# 4. ΠΕΔΙΑ
# 4.1 ΔΙΕΥΘΥΝΣΗ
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

# 4.2 ΔΡΟΜΟΙ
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

# 5. ΤΥΠΟΙ
KINDS = {
    "bicycle": Kind(
        title="Bicycle facilities",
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
        shapes=("Polygon", "Point"),
        fields=("NAME_EN", "NAME_EL", "TYPE", "ID"),
        required=("NAME_EN", "NAME_EL", "TYPE"),
    ),
    "buildings": Kind(
        title="Building footprints",
        shapes=("Polygon",),
        fields=("NAME", "NAME_EN", "TYPE", "CATEG", "LAT", "LONG", *ADDRESS, "ID"),
        allowed={"TYPE": ("Building", "Footprint", "Property Boundaries", "Parcel")},
    ),
    "closures": Kind(
        title="Road closures",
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
    "parking": Kind(
        title="Parking features",
        shapes=("Polygon",),
        fields=("TYPE", "NAME", "NAME_EN", "ATTR", "LAT", "LONG", "ID"),
        required=("TYPE",),
        allowed={"TYPE": ("Lot", "Garage", "Disabled accessible parking lot")},
    ),
    "parks": Kind(
        title="Parks and protected areas",
        shapes=("Polygon",),
        fields=("TYPE", "NAME", "NAME_EN", "ID"),
        required=("TYPE",),
    ),
    "poi": Kind(
        title="Points of interest",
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
        title="Roads", shapes=("LineString",), fields=ROAD_FIELDS, allowed=ROAD_ALLOWED
    ),
    "trails": Kind(
        title="Trails and pedestrian paths",
        shapes=("LineString",),
        fields=ROAD_FIELDS,
        allowed=ROAD_ALLOWED,
    ),
    "transit": Kind(
        title="Transit station footprints",
        shapes=("Polygon", "Point"),
        fields=("STN_NAME", "STN_NAME_E", "LAT", "LONG", "AGENCY", "STN_TYPE", "ID"),
        required=("STN_NAME", "AGENCY"),
    ),
    "water": Kind(
        title="Water bodies",
        shapes=("Polygon", "LineString"),
        fields=("TYPE", "NAME", "NAME_EN", "ID"),
        required=("TYPE",),
    ),
    "other": Kind(
        title="Not accepted by Google", shapes=("Point", "LineString", "Polygon")
    ),
}

# 6. DBF
DBF_NAMES = {
    "BIKE_FACILITY_CATEGORY": "BIKE_CATEG",
    "BIKE_FACILITY_TYPE": "BIKE_TYPE",
    "BIKE_SAFETY": "BIKE_SAFE",
    "CON_START_TIME": "CON_START",
    "CON_END_TIME": "CON_END",
    "PRIVATE_RESTR": "PRIV_RESTR",
    "UNDER_CONST": "UND_CONST",
}

# 7. ΑΠΟΡΡΗΤΟ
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
