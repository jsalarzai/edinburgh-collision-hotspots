"""Score three simple ways to predict next year's hotspots."""

import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_FOLDER / "src" / "visualization"))

from map_hotspots import SQUARES_PATH, top_squares

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "baselines.csv"
FIRST_YEAR = 2021
TEST_YEARS = [2023, 2024, 2025]
ROAD_SHARES = [0.05, 0.10, 0.20]


def pull_to_expected(total, road_m):
    """Pull each count towards what we expect for that length of road."""
    expected = total.sum() / road_m.sum() * road_m
    # How different the squares really are, after removing normal luck
    spread = ((total - expected) ** 2 - expected).sum() / (expected**2).sum()
    # The less we expect in a square, the less we trust its own count
    trust = spread * expected / (1 + spread * expected)
    return trust * total + (1 - trust) * expected


def make_baselines(squares, test_year):
    """Predict one year, using only the years before it."""
    past = [f"crashes_{year}" for year in range(FIRST_YEAR, test_year)]
    total = squares[past].sum(axis=1)
    return {
        "last year": squares[past[-1]],
        "average": total / len(past),
        "pulled average": pull_to_expected(total, squares["road_m"]) / len(past),
    }


def percent_found(squares, prediction, test_year, road_share):
    """Return the % of the year's crashes that are in the top squares."""
    ranked = squares.assign(prediction=prediction)
    top = ranked["square_id"].isin(top_squares(ranked, "prediction", road_share))
    crashes = squares[f"crashes_{test_year}"]
    return 100 * crashes[top].sum() / crashes.sum()


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    rows = []
    for test_year in TEST_YEARS:
        for name, prediction in make_baselines(squares, test_year).items():
            row = {"test_year": test_year, "baseline": name}
            for share in ROAD_SHARES:
                found = percent_found(squares, prediction, test_year, share)
                percent = round(100 * share)
                row[f"found_{percent}"] = round(found, 1)
                row[f"index_{percent}"] = round(found / percent, 2)
            rows.append(row)
    table = pd.DataFrame(rows)
    table.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    columns = ["test_year", "baseline", "found_10", "index_5", "index_10", "index_20"]
    print(table[columns].to_string(index=False))
