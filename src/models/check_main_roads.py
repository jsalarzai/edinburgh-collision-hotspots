"""Check a very simple rule: look only at the main roads."""

import sys

import geopandas as gpd
import pandas as pd
from baselines import TEST_YEARS
from train_models import FEATURES_PATH, PROJECT_FOLDER, percent_found

sys.path.append(str(PROJECT_FOLDER / "src" / "data"))

from build_grid import ROADS_PATH
from build_squares import CRASHES_PATH

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "main_roads_check.csv"


def on_main_road(crashes, roads):
    """Return True for each crash that is closer to a main road than to other roads."""
    x, y = crashes["location_easting_osgr"], crashes["location_northing_osgr"]
    places = gpd.GeoSeries(gpd.points_from_xy(x, y), crs=roads.crs)
    main = roads["road_function"].isin(["Motorway", "A Road"])
    to_main = places.distance(roads[main].union_all())
    to_other = places.distance(roads[~main].union_all())
    return to_main < to_other


if __name__ == "__main__":
    table = pd.read_csv(FEATURES_PATH)
    roads = gpd.read_file(ROADS_PATH)
    crashes = pd.read_csv(CRASHES_PATH, parse_dates=["date_time"])
    crashes["main_road"] = on_main_road(crashes, roads)
    main_roads = 100 * crashes.groupby(crashes["date_time"].dt.year)["main_road"].mean()

    rows = []
    for year in TEST_YEARS:
        test = table[table["target_year"] == year]
        rows.append(
            {
                "year": year,
                "top_squares": percent_found(test, test["past_average"], 0.10),
                "main_roads": round(main_roads[year], 1),
            }
        )
    results = pd.DataFrame(rows)
    results.to_csv(OUTPUT_PATH, index=False)

    length = 100 * test["main_road_m"].sum() / test["road_m"].sum()
    print("Saved:", OUTPUT_PATH.name)
    print("Main roads, part of the road length (%):", round(length, 1))
    print("Part of the crashes found (%):")
    print(results.to_string(index=False))