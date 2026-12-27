"""Check if the predictions are worse in poorer areas. For checking only."""

import pandas as pd
from baselines import TEST_YEARS
from final_test import predict_final
from train_models import FEATURES_PATH, PROJECT_FOLDER, top_squares

DEPRIVATION_PATH = PROJECT_FOLDER / "01_data" / "external" / "edinburgh_deprivation.csv"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "fairness_check.csv"

# Scotland has 6,976 small areas. Rank 1 is the most deprived.
EDGES = [0, 1395, 2790, 4185, 5580, 6976]
NAMES = ["1 (most deprived)", "2", "3", "4", "5 (least deprived)"]


def find_groups(postcodes, size=500):
    """Return the deprivation group of each square, from its middle postcode."""
    x = postcodes["easting"] // size * size
    y = postcodes["northing"] // size * size
    square_id = x.astype(str) + "_" + y.astype(str)
    middle = postcodes.groupby(square_id)["deprivation_rank"].median()
    return pd.cut(middle, EDGES, labels=NAMES).astype(str)


def predict_years(table, groups):
    """Predict each test year, and mark the crashes that the top squares find."""
    years = []
    for year in TEST_YEARS:
        test = predict_final(table, year)
        test["group"] = test["square_id"].map(groups).fillna("no postcodes")
        top = test["square_id"].isin(top_squares(test, "past_average"))
        test["found"] = test["crashes"].where(top, 0)
        years.append(test)
    return pd.concat(years)


def compare_groups(tests):
    """Compare the predicted and the real crashes in each group."""
    result = tests.groupby("group").agg(
        squares=("square_id", "nunique"),
        real=("crashes", "sum"),
        past_average=("past_average", "sum"),
        model=("model", "sum"),
        found=("found", "sum"),
    )
    result["found_%"] = 100 * result.pop("found") / result["real"]
    return result.round().astype(int)


if __name__ == "__main__":
    groups = find_groups(pd.read_csv(DEPRIVATION_PATH))
    tests = predict_years(pd.read_csv(FEATURES_PATH), groups)
    result = compare_groups(tests)
    result.to_csv(OUTPUT_PATH)

    print("Saved:", OUTPUT_PATH.name)
    print("Crashes in 2023, 2024 and 2025 together:")
    print(result.to_string())
