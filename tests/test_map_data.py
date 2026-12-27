"""Check the traffic counts and the road network."""

import build_roads
import build_traffic
import geopandas as gpd
import pandas as pd
import pytest
from build_data import clean_crashes


@pytest.fixture(scope="module")
def roads():
    """Load the saved Edinburgh roads."""
    return gpd.read_file(build_roads.OUTPUT_PATH)


def test_one_traffic_row_per_place_and_year():
    traffic = build_traffic.clean_traffic(pd.read_csv(build_traffic.RAW_PATH))
    assert not traffic.duplicated(["count_point_id", "year"]).any()
    assert (traffic["all_motor_vehicles"] > 0).all()


def test_each_road_appears_once(roads):
    assert roads["road_id"].is_unique


def test_roads_are_measured_in_metres(roads):
    assert roads.crs.to_epsg() == 27700
    assert (roads["length_m"] > 0).all()


def test_most_crashes_are_near_a_road(roads):
    crashes = clean_crashes()
    points = gpd.GeoDataFrame(
        geometry=gpd.points_from_xy(
            crashes["location_easting_osgr"], crashes["location_northing_osgr"]
        ),
        crs="EPSG:27700",
    )
    nearest = points.sjoin_nearest(roads, distance_col="distance_m")
    distance = nearest.groupby(level=0)["distance_m"].first()
    assert len(distance) == 2389
    assert (distance <= 20).mean() > 0.95
