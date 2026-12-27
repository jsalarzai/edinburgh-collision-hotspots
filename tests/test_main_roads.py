"""Check the rule that looks only at the main roads."""

import geopandas as gpd
import pandas as pd
from check_main_roads import on_main_road
from shapely import LineString


def test_each_crash_goes_to_the_closest_type_of_road():
    roads = gpd.GeoDataFrame(
        {"road_function": ["A Road", "Local Road"]},
        geometry=[LineString([(0, 0), (100, 0)]), LineString([(0, 50), (100, 50)])],
        crs="EPSG:27700",
    )
    crashes = pd.DataFrame(
        {"location_easting_osgr": [50, 50], "location_northing_osgr": [10, 40]}
    )
    assert on_main_road(crashes, roads).tolist() == [True, False]