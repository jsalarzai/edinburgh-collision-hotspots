"""Check if the hotspots change when the squares are smaller or larger."""

import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd
from map_hotspots import top_squares

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_FOLDER / "src" / "data"))

from build_grid import ROADS_PATH, build_grid
from build_squares import CRASHES_PATH, count_crashes

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "square_sizes.csv"
SIZES = [250, 500, 1000]


def make_squares(roads, crashes, size):
    """Return squares of one size, with crash counts."""
    squares = count_crashes(build_grid(roads, size), crashes, size)
    past = ["crashes_2021", "crashes_2022", "crashes_2023"]
    squares["past_crashes"] = squares[past].sum(axis=1)
    return squares


def percent_in_top(squares, rank_by, count):
    """Rank the squares by one column. Return the % of crashes in the top ones."""
    top = squares["square_id"].isin(top_squares(squares, rank_by))
    return round(100 * squares.loc[top, count].sum() / squares[count].sum(), 1)


def hotspot_area(squares):
    """Join the top squares into one shape."""
    top = squares["square_id"].isin(top_squares(squares, "crashes"))
    return squares[top].union_all()


if __name__ == "__main__":
    roads = gpd.read_file(ROADS_PATH)
    crashes = pd.read_csv(CRASHES_PATH, parse_dates=["date_time"])
    area_500 = hotspot_area(make_squares(roads, crashes, 500))

    rows = []
    for size in SIZES:
        squares = make_squares(roads, crashes, size)
        shared = hotspot_area(squares).intersection(area_500).area / area_500.area
        rows.append(
            {
                "size_m": size,
                "squares": len(squares),
                "no_crash": round(100 * (squares["crashes"] == 0).mean(), 1),
                "same_place": round(100 * shared, 1),
                "same_years": percent_in_top(squares, "crashes", "crashes"),
                "next_year": percent_in_top(squares, "past_crashes", "crashes_2024"),
            }
        )
    table = pd.DataFrame(rows)
    table.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print(table.to_string(index=False))
