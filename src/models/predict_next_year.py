"""Let the final model choose places for 2026, and save its reasons."""

import sys
from pathlib import Path

import geopandas as gpd
import numpy as np

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
for folder in ["data", "features", "visualization"]:
    sys.path.append(str(PROJECT_FOLDER / "src" / folder))

from build_features import TARGET_YEARS, build_features
from build_grid import ROADS_PATH
from explain_square import explain
from final_test import FINAL_MODEL
from map_hotspots import SQUARES_PATH, top_squares
from train_models import FEATURES, make_models

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "dashboard_model.csv"
NEXT_YEAR = 2026
SMALL = 3

# Seven clues are too many to read quickly, so put them in four groups
REASONS = {
    "crashes_here": ["last_year", "past_average"],
    "crashes_nearby": ["nearby_average"],
    "roads_and_junctions": ["road_m", "main_road_m", "junctions"],
    "traffic": ["main_traffic"],
}


def predict_next_year(squares, roads):
    """Train on every year we have, then predict the next year and say why."""
    # We do not use any crashes from this year, so leave the column empty
    squares = squares.assign(**{f"crashes_{NEXT_YEAR}": np.nan})
    table = build_features(squares, roads, [*TARGET_YEARS, NEXT_YEAR])
    train = table[table["target_year"] < NEXT_YEAR]
    new = table[table["target_year"] == NEXT_YEAR].reset_index(drop=True)
    model = make_models()[FINAL_MODEL].fit(train[FEATURES], train["crashes"])

    times = explain(model, new)
    reasons = {name: times[clues].prod(axis=1) for name, clues in REASONS.items()}
    numbers = new[["square_id", "road_m"]]
    return numbers.assign(model_number=model.predict(new[FEATURES]), **reasons)


def build_model_list(squares, roads):
    """Return the model's list, its number and its reasons for each square."""
    table = predict_next_year(squares, roads)
    chosen = table["square_id"].isin(top_squares(table, "model_number"))
    table = table.drop(columns="road_m").round(2)
    table.insert(1, "model_first", chosen)

    # The reasons could give away a very small number of crashes, so hide them
    crashes = squares.set_index("square_id")["crashes"]
    small = table["square_id"].map(crashes) < SMALL
    table.loc[small, ["model_number", *REASONS]] = np.nan
    return table


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    roads = gpd.read_file(ROADS_PATH)
    table = build_model_list(squares, roads)
    table.to_csv(OUTPUT_PATH, index=False)

    model_list = set(table.loc[table["model_first"], "square_id"])
    average_list = top_squares(squares, "crashes")
    inside = squares["square_id"].isin(model_list)
    percent = 100 * squares.loc[inside, "crashes"].sum() / squares["crashes"].sum()
    print("Saved:", OUTPUT_PATH.name)
    print("Places on the model's list:", len(model_list))
    print("Also on the simple average list:", len(model_list & average_list))
    print("Part of the 2021 to 2025 crashes in these places (%):", round(percent, 1))
    print()
    print(table.nlargest(5, "model_number").to_string(index=False))
