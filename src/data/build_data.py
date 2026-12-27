"""Build the clean Edinburgh crash table and save it as a file."""

from pathlib import Path

import pandas as pd
from join import build_crash_table

OUTPUT_PATH = (
    Path(__file__).resolve().parents[2]
    / "01_data"
    / "processed"
    / "edinburgh_crashes.csv"
)

COLUMNS = [
    "collision_index",
    "date_time",
    "location_easting_osgr",
    "location_northing_osgr",
    "longitude",
    "latitude",
    "collision_severity",
    "road_type",
    "speed_limit",
    "junction_detail",
    "light_conditions",
    "weather_conditions",
    "road_surface_conditions",
    "number_of_vehicles",
    "number_of_casualties",
]


def clean_crashes():
    """Return the crash table with real dates and only the useful columns."""
    crashes = build_crash_table()
    crashes["date_time"] = pd.to_datetime(
        crashes["date"] + " " + crashes["time"], format="%d/%m/%Y %H:%M"
    )
    count_columns = [
        name for name in crashes.columns if name.startswith(("hurt_", "vehicles_"))
    ]
    return crashes[COLUMNS + count_columns].sort_values(
        ["date_time", "collision_index"]
    )


if __name__ == "__main__":
    crashes = clean_crashes()
    crashes.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Rows:", len(crashes))
    print("Columns:", len(crashes.columns))
    print("First crash:", crashes["date_time"].min())
    print("Last crash: ", crashes["date_time"].max())
