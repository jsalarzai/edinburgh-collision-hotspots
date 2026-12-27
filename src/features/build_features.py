"""Build one table with the clues that the models can use."""

import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd
import shapely

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_FOLDER / "src" / "data"))

from build_grid import ROADS_PATH, build_grid
from build_squares import OUTPUT_PATH as SQUARES_PATH
from main_traffic import TRAFFIC_PATH, cut_main_roads, traffic_by_square

OUTPUT_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_features.csv"
FIRST_YEAR = 2021
TARGET_YEARS = [2022, 2023, 2024, 2025]


def count_junctions(roads, size=500):
    """Count the places in each square where three or more roads meet."""
    lines = roads.geometry.explode().values
    ends = [shapely.get_point(lines, 0), shapely.get_point(lines, -1)]
    points = pd.concat([pd.DataFrame(shapely.get_coordinates(end)) for end in ends])
    roads_at_point = points.round().value_counts()
    junctions = roads_at_point[roads_at_point >= 3].reset_index()
    corner = (junctions[[0, 1]] // size * size).astype(int).astype(str)
    return (corner[0] + "_" + corner[1]).value_counts()


def average_nearby(squares, column, size=500):
    """Return the average of the squares that touch each square."""
    value = squares.set_index("square_id")[column]
    corner = squares["square_id"].str.split("_", expand=True).astype(int)
    steps = [-size, 0, size]
    nearby = [
        ((corner[0] + x).astype(str) + "_" + (corner[1] + y).astype(str)).map(value)
        for x in steps
        for y in steps
        if (x, y) != (0, 0)
    ]
    return pd.concat(nearby, axis=1).mean(axis=1).fillna(0)


def build_features(squares, roads, years=TARGET_YEARS):
    """Return one row for each square and target year."""
    main_roads = roads[roads["road_function"].isin(["Motorway", "A Road"])]
    main_road_m = build_grid(main_roads).set_index("square_id")["road_m"]
    base = squares[["square_id", "road_m"]].copy()
    base["main_road_m"] = base["square_id"].map(main_road_m).fillna(0)
    base["junctions"] = base["square_id"].map(count_junctions(roads))
    base["junctions"] = base["junctions"].fillna(0).astype(int)
    pieces = cut_main_roads(roads)
    traffic = pd.read_csv(TRAFFIC_PATH)

    tables = []
    for target in years:
        # Use only the years before the target year
        past = [f"crashes_{year}" for year in range(FIRST_YEAR, target)]
        table = base.copy()
        table.insert(1, "target_year", target)
        main_traffic = traffic_by_square(pieces, traffic, target - 1)
        table["main_traffic"] = table["square_id"].map(main_traffic).fillna(0)
        table["last_year"] = squares[past[-1]]
        table["past_average"] = squares[past].mean(axis=1)
        nearby = squares.assign(past_average=table["past_average"])
        table["nearby_average"] = average_nearby(nearby, "past_average")
        table["crashes"] = squares[f"crashes_{target}"]
        tables.append(table)
    return pd.concat(tables, ignore_index=True)


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    roads = gpd.read_file(ROADS_PATH)
    features = build_features(squares, roads)
    features.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Rows:", len(features))
    print("Missing values:", features.isna().sum().sum())
    top = features[features["target_year"] == 2024].nlargest(1, "past_average")
    print(top.T.to_string(header=False))
