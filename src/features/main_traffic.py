"""Estimate the traffic on the main roads in each square."""

import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_FOLDER / "src" / "data"))

from build_grid import ROADS_PATH, make_squares
from build_traffic import OUTPUT_PATH as TRAFFIC_PATH


def cut_main_roads(roads, size=500):
    """Return the motorways and A roads, cut at the edges of the squares."""
    main_roads = roads[roads["road_function"].isin(["Motorway", "A Road"])]
    return gpd.overlay(
        main_roads[["road_number", "geometry"]],
        make_squares(main_roads, size),
        how="intersection",
        keep_geom_type=True,
    )


def traffic_by_square(pieces, traffic, year):
    """Return thousands of vehicle kilometres per day in each square."""
    counts = traffic[(traffic["year"] == year) & (traffic["road_type"] == "Major")]
    places = gpd.GeoDataFrame(
        counts[["road_name", "all_motor_vehicles"]],
        geometry=gpd.points_from_xy(counts["easting"], counts["northing"]),
        crs=pieces.crs,
    )
    results = []
    for number, road in pieces.groupby("road_number"):
        # Use the nearest count place on the same road
        same_road = places[places["road_name"] == number]
        near = road.sjoin_nearest(same_road)
        near = near[~near.index.duplicated()]
        vehicle_km = near.length / 1000 * near["all_motor_vehicles"] / 1000
        results.append(vehicle_km.groupby(near["square_id"]).sum())
    return pd.concat(results).groupby(level=0).sum().round(2)


if __name__ == "__main__":
    pieces = cut_main_roads(gpd.read_file(ROADS_PATH))
    traffic = pd.read_csv(TRAFFIC_PATH)
    result = traffic_by_square(pieces, traffic, 2023)

    missing = set(pieces["road_number"]) - set(traffic["road_name"])
    print("Main roads with no traffic count:", len(missing))
    print("Squares with a main road:", len(result))
    print("Three busiest squares in 2023 (thousand vehicle km per day):")
    print(result.nlargest(3).to_string(header=False))
