"""Build the small table behind the dashboard, with one row for each square."""

import sys
from pathlib import Path

import geopandas as gpd
import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
for folder in ["data", "models", "visualization"]:
    sys.path.append(str(PROJECT_FOLDER / "src" / folder))

from build_grid import ROADS_PATH
from build_squares import CRASHES_PATH, find_square
from likely_range import likely_range
from main_traffic import TRAFFIC_PATH, cut_main_roads, traffic_by_square
from map_hotspots import SQUARES_PATH, top_squares

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "dashboard_squares.csv"
LAST_YEAR = 2025
SMALL = 3
SMALL_TEXT = "fewer than 3"


def biggest_streets(table, amount):
    """Return the names of the two streets with the biggest amount."""
    total = table.groupby(["square_id", "road_name"])[amount].sum()
    biggest = total.groupby("square_id").nlargest(2).droplevel(0).reset_index()
    return biggest.groupby("square_id")["road_name"].agg(", ".join)


def name_streets(squares, crashes, roads):
    """Name each square by its streets, so that people can find it."""
    named = roads.dropna(subset="road_name")[["road_name", "geometry"]]
    pieces = gpd.overlay(named, squares[["square_id", "geometry"]], keep_geom_type=True)
    longest = biggest_streets(pieces.assign(length=pieces.length), "length")

    x, y = crashes["location_easting_osgr"], crashes["location_northing_osgr"]
    points = gpd.GeoDataFrame(
        {"square_id": find_square(crashes), "crashes": 1},
        geometry=gpd.points_from_xy(x, y),
        crs=roads.crs,
    )
    near = points.sjoin_nearest(named)
    most_crashes = biggest_streets(near[~near.index.duplicated()], "crashes")

    # With very few crashes, the street name could point to one person's crash
    enough = squares["crashes"] >= SMALL
    streets = squares["square_id"].map(most_crashes).where(enough)
    streets = streets.fillna(squares["square_id"].map(longest))
    return streets.fillna("No street name")


def vehicles_per_day(squares, roads, traffic):
    """Return the average traffic on the main roads in each square."""
    pieces = cut_main_roads(roads)
    main_road_km = pieces.length.groupby(pieces["square_id"]).sum() / 1000
    vehicle_km = traffic_by_square(pieces, traffic, LAST_YEAR) * 1000
    return squares["square_id"].map(vehicle_km / main_road_km).round(-2)


def hide_small(counts):
    """Write the counts as text, and hide the very small ones."""
    return counts.astype(str).where(counts >= SMALL, SMALL_TEXT)


def build_dashboard(squares, crashes, roads, traffic):
    """Return everything that the dashboard shows about each square."""
    ranges = likely_range(squares, LAST_YEAR + 1)
    likely = ranges["low"].astype(str) + " to " + ranges["high"].astype(str)
    enough = squares["crashes"] >= SMALL
    return pd.DataFrame(
        {
            "square_id": squares["square_id"],
            "streets": name_streets(squares, crashes, roads),
            "look_first": squares["square_id"].isin(top_squares(squares, "crashes")),
            "crashes": hide_small(squares["crashes"]),
            "fatal_or_serious": hide_small(squares["fatal_or_serious"]),
            "past_average": ranges["past_average"].where(enough),
            "likely_next_year": likely.where(ranges["high"] >= SMALL, SMALL_TEXT),
            "vehicles_per_day": vehicles_per_day(squares, roads, traffic),
        }
    )


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    crashes = pd.read_csv(CRASHES_PATH)
    roads = gpd.read_file(ROADS_PATH)
    traffic = pd.read_csv(TRAFFIC_PATH)
    table = build_dashboard(squares, crashes, roads, traffic)
    table.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Squares:", len(table))
    print("Squares to look at first:", table["look_first"].sum())
    print("Squares with fewer than 3 crashes:", (table["crashes"] == SMALL_TEXT).sum())
    print()
    columns = ["streets", "crashes", "past_average", "likely_next_year"]
    print(table.nlargest(5, "past_average")[columns].to_string(index=False))
