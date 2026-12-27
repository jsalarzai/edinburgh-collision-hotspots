"""Count the crashes in each 500 m square."""

from pathlib import Path

import geopandas as gpd
import pandas as pd

DATA_FOLDER = Path(__file__).resolve().parents[2] / "01_data" / "processed"
GRID_PATH = DATA_FOLDER / "edinburgh_grid_500m.gpkg"
CRASHES_PATH = DATA_FOLDER / "edinburgh_crashes.csv"
OUTPUT_PATH = DATA_FOLDER / "edinburgh_squares_500m.gpkg"


def find_square(crashes, size=500):
    """Return the ID of the square that each crash is in."""
    # Round down to the left and bottom edge of the square
    x = (crashes["location_easting_osgr"] // size * size).astype(int)
    y = (crashes["location_northing_osgr"] // size * size).astype(int)
    return x.astype(str) + "_" + y.astype(str)


def count_crashes(grid, crashes, size=500):
    """Return the grid with crash counts for each year and in total."""
    square_id = find_square(crashes, size)
    year = "crashes_" + crashes["date_time"].dt.year.astype(str)
    counts = pd.crosstab(square_id, year)
    counts["crashes"] = counts.sum(axis=1)

    serious = crashes["collision_severity"].isin(["Fatal", "Serious"])
    counts["fatal_or_serious"] = serious.groupby(square_id).sum()

    # Squares with no crash are not in the counts, so give them 0
    counts = counts.reindex(grid["square_id"], fill_value=0)
    return grid.merge(counts, left_on="square_id", right_index=True)


if __name__ == "__main__":
    grid = gpd.read_file(GRID_PATH)
    crashes = pd.read_csv(CRASHES_PATH, parse_dates=["date_time"])
    squares = count_crashes(grid, crashes)
    squares.to_file(OUTPUT_PATH)

    print("Saved:", OUTPUT_PATH.name)
    print("Squares:", len(squares))
    print("Crashes in the squares:", squares["crashes"].sum())
    print("Fatal or serious:", squares["fatal_or_serious"].sum())
    print("Squares with no crash:", (squares["crashes"] == 0).sum())
    print()
    columns = ["square_id", "road_m", "crashes", "fatal_or_serious"]
    print(squares.nlargest(5, "crashes")[columns].to_string(index=False))
