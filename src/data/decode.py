"""Turn STATS19 code numbers into words."""

from load_data import load_edinburgh

# Codes that are not listed here, such as 9 (unknown), become missing
COLLISION_CODES = {
    "collision_severity": {1: "Fatal", 2: "Serious", 3: "Slight"},
    "road_type": {
        1: "Roundabout",
        2: "One-way street",
        3: "Dual carriageway",
        6: "Single carriageway",
        7: "Slip road",
        12: "One-way street or slip road",
    },
    "junction_detail": {
        0: "Not at a junction, or roundabout",
        13: "T or staggered junction",
        16: "Crossroads",
        17: "More than four arms",
        18: "Private drive",
        19: "Other junction",
    },
    "light_conditions": {
        1: "Daylight",
        4: "Dark, street lights on",
        5: "Dark, street lights off",
        6: "Dark, no street lights",
        7: "Dark, lighting unknown",
    },
    "weather_conditions": {
        1: "Fine",
        2: "Rain",
        3: "Snow",
        4: "Fine, high winds",
        5: "Rain, high winds",
        6: "Snow, high winds",
        7: "Fog or mist",
        8: "Other",
    },
    "road_surface_conditions": {
        1: "Dry",
        2: "Wet or damp",
        3: "Snow",
        4: "Frost or ice",
        5: "Flood",
        6: "Oil or diesel",
        7: "Mud",
    },
}

VEHICLE_CODES = {
    "vehicle_type": {
        1: "Bicycle",
        2: "Motorcycle",
        3: "Motorcycle",
        4: "Motorcycle",
        5: "Motorcycle",
        23: "Motorcycle",
        97: "Motorcycle",
        8: "Car or taxi",
        9: "Car or taxi",
        11: "Bus or coach",
        19: "Van or lorry",
        20: "Van or lorry",
        21: "Van or lorry",
        98: "Van or lorry",
        10: "Other",
        16: "Other",
        17: "Other",
        18: "Other",
        22: "Other",
        33: "Other",
        90: "Other",
    },
}

CASUALTY_CODES = {
    "casualty_severity": {1: "Fatal", 2: "Serious", 3: "Slight"},
    "casualty_class": {1: "Driver or rider", 2: "Passenger", 3: "Pedestrian"},
    "casualty_type": {
        0: "Pedestrian",
        1: "Cyclist",
        2: "Motorcyclist",
        3: "Motorcyclist",
        4: "Motorcyclist",
        5: "Motorcyclist",
        23: "Motorcyclist",
        97: "Motorcyclist",
        8: "Car or taxi",
        9: "Car or taxi",
        11: "Bus or coach",
        19: "Van or lorry",
        20: "Van or lorry",
        21: "Van or lorry",
        98: "Van or lorry",
        10: "Other",
        16: "Other",
        17: "Other",
        18: "Other",
        22: "Other",
        33: "Other",
        90: "Other",
    },
}


def decode(table, codes):
    """Return a copy of the table with code numbers replaced by words."""
    table = table.copy()
    for column, names in codes.items():
        table[column] = table[column].map(names)
    return table


if __name__ == "__main__":
    collisions, vehicles, casualties = load_edinburgh()
    collisions = decode(collisions, COLLISION_CODES)
    vehicles = decode(vehicles, VEHICLE_CODES)
    casualties = decode(casualties, CASUALTY_CODES)

    for column in CASUALTY_CODES:
        print(casualties[column].value_counts(dropna=False))
        print()
