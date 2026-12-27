"""Find where the final model is most wrong."""

import geopandas as gpd
import pandas as pd
from final_test import FINAL_YEAR, predict_final
from train_models import FEATURES_PATH, PROJECT_FOLDER

DATA_FOLDER = PROJECT_FOLDER / "01_data" / "processed"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "errors_by_group.csv"
EDGES = [0, 0.3, 0.5, 1, 2, 3, 100]
NAMES = ["under 0.3", "0.3 to 0.5", "0.5 to 1", "1 to 2", "2 to 3", "over 3"]


def compare_groups(test):
    """Compare the model, the past average and the real crashes in each group."""
    group = pd.cut(test["model"], EDGES, labels=NAMES)
    result = test.groupby(group, observed=True).agg(
        squares=("crashes", "size"),
        model=("model", "mean"),
        past_average=("past_average", "mean"),
        real=("crashes", "mean"),
    )
    return result.round(2)


def main_street(crashes, roads, square_id):
    """Return the street with the most crashes in a square."""
    x, y = map(int, square_id.split("_"))
    near = crashes.cx[x : x + 499.9, y : y + 499.9].sjoin_nearest(roads)
    return near["road_name"].value_counts().index[0]


if __name__ == "__main__":
    test = predict_final(pd.read_csv(FEATURES_PATH), FINAL_YEAR)
    groups = compare_groups(test)
    groups.to_csv(OUTPUT_PATH, index_label="model_says")
    print("Saved:", OUTPUT_PATH.name)
    print(groups.to_string())

    table = pd.read_csv(DATA_FOLDER / "edinburgh_crashes.csv")
    points = gpd.points_from_xy(
        table["location_easting_osgr"], table["location_northing_osgr"]
    )
    crashes = gpd.GeoDataFrame(geometry=points, crs="EPSG:27700")
    roads = gpd.read_file(DATA_FOLDER / "edinburgh_roads.gpkg")

    test["too_low_by"] = test["crashes"] - test["model"]
    worst = test.nlargest(5, "too_low_by").round(1)
    worst["street"] = [main_street(crashes, roads, i) for i in worst["square_id"]]
    print()
    print("The five squares where the model was most too low:")
    columns = ["square_id", "street", "model", "past_average", "crashes"]
    print(worst[columns].to_string(index=False))

    empty = test[test["past_average"] == 0]
    print()
    print("Squares with no crash from 2021 to 2024:", len(empty))
    print("Crashes in them in 2025:", empty["crashes"].sum())
