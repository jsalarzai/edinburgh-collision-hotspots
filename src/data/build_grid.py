"""Divide Edinburgh into squares and measure the road length in each one."""

from pathlib import Path

import geopandas as gpd
from shapely import box

DATA_FOLDER = Path(__file__).resolve().parents[2] / "01_data" / "processed"
ROADS_PATH = DATA_FOLDER / "edinburgh_roads.gpkg"
OUTPUT_PATH = DATA_FOLDER / "edinburgh_grid_500m.gpkg"


def make_squares(roads, size):
    """Return squares that cover the whole road map."""
    left, bottom, right, top = roads.total_bounds
    squares = [
        {"square_id": f"{x}_{y}", "geometry": box(x, y, x + size, y + size)}
        for x in range(int(left // size) * size, int(right) + 1, size)
        for y in range(int(bottom // size) * size, int(top) + 1, size)
    ]
    return gpd.GeoDataFrame(squares, crs=roads.crs)


def build_grid(roads, size=500):
    """Return every square that contains a road, with its road length."""
    squares = make_squares(roads, size)
    # Cut each road where it crosses from one square into the next
    pieces = gpd.overlay(
        roads[["geometry"]], squares, how="intersection", keep_geom_type=True
    )
    lengths = pieces.length.groupby(pieces["square_id"]).sum()
    squares["road_m"] = squares["square_id"].map(lengths).round(1)
    return squares[squares["road_m"] > 0].reset_index(drop=True)


if __name__ == "__main__":
    roads = gpd.read_file(ROADS_PATH)
    grid = build_grid(roads)
    grid.to_file(OUTPUT_PATH)

    print("Saved:", OUTPUT_PATH.name)
    print("Squares with a road:", len(grid))
    print("Road length in the squares, km:", round(grid["road_m"].sum() / 1000, 1))
    print("Road length in the road map, km:", round(roads.length.sum() / 1000, 1))
    print("Middle square, metres of road:", round(grid["road_m"].median()))
