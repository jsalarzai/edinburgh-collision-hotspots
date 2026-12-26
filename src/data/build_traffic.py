"""Download Edinburgh traffic counts and save the years we need."""

from pathlib import Path

import pandas as pd

URL = (
    "https://storage.googleapis.com/dft-statistics/road-traffic/downloads/"
    "aadf/local_authority_id/dft_aadf_local_authority_id_29.csv"
)
DATA_FOLDER = Path(__file__).resolve().parents[2] / "01_data"
RAW_PATH = DATA_FOLDER / "external" / "edinburgh_traffic_raw.csv"
OUTPUT_PATH = DATA_FOLDER / "processed" / "edinburgh_traffic.csv"

COLUMNS = [
    "count_point_id",
    "year",
    "road_name",
    "road_type",
    "easting",
    "northing",
    "link_length_km",
    "estimation_method",
    "pedal_cycles",
    "all_motor_vehicles",
]


def clean_traffic(raw):
    """Keep 2021 to 2025, with one row per count point and year."""
    traffic = raw.loc[raw["year"].between(2021, 2025), COLUMNS]
    return traffic.sort_values(["count_point_id", "year"])


if __name__ == "__main__":
    raw = pd.read_csv(URL)
    raw.to_csv(RAW_PATH, index=False)

    traffic = clean_traffic(raw)
    traffic.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Rows:", len(traffic))
    print("Different places:", traffic["count_point_id"].nunique())
    print()
    print(pd.crosstab(traffic["year"], traffic["estimation_method"]))
    print()
    print(pd.crosstab(traffic["year"], traffic["road_type"]))
    