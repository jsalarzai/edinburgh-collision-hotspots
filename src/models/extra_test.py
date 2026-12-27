"""Test the methods on January to June 2026. Run this once, after the rules are saved."""

import sys

import geopandas as gpd
import pandas as pd
from baselines import SQUARES_PATH
from check_main_roads import on_main_road
from final_test import predict_final, summarise
from train_models import PROJECT_FOLDER

for folder in ["data", "features"]:
    sys.path.append(str(PROJECT_FOLDER / "src" / folder))

from build_features import TARGET_YEARS, build_features
from build_grid import ROADS_PATH
from build_squares import find_square
from load_data import EDINBURGH_CODE, RAW_FOLDER

NEW_PATH = RAW_FOLDER / "dft-road-casualty-statistics-collision-provisional-2026.csv"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "extra_test.csv"
NEW_YEAR = 2026


def keep_first_half(crashes):
    """Keep the Edinburgh crashes from January to June."""
    in_edinburgh = crashes["local_authority_highway_current"] == EDINBURGH_CODE
    month = pd.to_datetime(crashes["date"], format="%d/%m/%Y").dt.month
    return crashes[in_edinburgh & (month <= 6)]


def add_new_year(squares, crashes):
    """Add the number of new crashes in each square."""
    counts = squares["square_id"].map(find_square(crashes).value_counts())
    return squares.assign(crashes_2026=counts.fillna(0).astype(int))


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    roads = gpd.read_file(ROADS_PATH)
    crashes = keep_first_half(pd.read_csv(NEW_PATH, low_memory=False))
    crashes = crashes[find_square(crashes).isin(squares["square_id"])]

    squares = add_new_year(squares, crashes)
    table = build_features(squares, roads, [*TARGET_YEARS, NEW_YEAR])
    test = predict_final(table, NEW_YEAR)
    results = summarise(test, ["last_year", "past_average", "model"])
    results.to_csv(OUTPUT_PATH, index_label="method")

    main_roads = on_main_road(crashes, roads)
    print("Saved:", OUTPUT_PATH.name)
    print("Crashes from January to June 2026:", test["crashes"].sum())
    print(results.to_string())
    print()
    print("Crashes on main roads:", main_roads.sum())
    print("Part of all crashes (%):", round(100 * main_roads.mean(), 1))