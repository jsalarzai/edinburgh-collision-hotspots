"""Train models to predict next year's hotspots and compare them with the average."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor, RandomForestRegressor
from sklearn.linear_model import PoissonRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import FunctionTransformer, StandardScaler

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_FOLDER / "src" / "visualization"))

from map_hotspots import top_squares

FEATURES_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_features.csv"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "model_check.csv"

# 2025 is not here, because we keep it for the final test
CHECK_YEARS = [2023, 2024]
FEATURES = [
    "road_m",
    "main_road_m",
    "junctions",
    "main_traffic",
    "last_year",
    "past_average",
    "nearby_average",
]


def make_models():
    """Return the models that we want to compare."""
    return {
        "count regression": make_pipeline(
            FunctionTransformer(np.log1p),  # Make very large numbers less extreme
            StandardScaler(),  # Put all the features on the same scale
            PoissonRegressor(alpha=1, max_iter=1000),
        ),
        "random forest": RandomForestRegressor(
            n_estimators=300, min_samples_leaf=5, random_state=0
        ),
        "gradient boosting": HistGradientBoostingRegressor(
            loss="poisson", max_iter=200, max_leaf_nodes=4, random_state=0
        ),
    }


def predict_year(table, year):
    """Train on the years before, then predict one year."""
    train = table[table["target_year"] < year]
    test = table[table["target_year"] == year]
    predictions = {"average (baseline)": test["past_average"]}
    for name, model in make_models().items():
        model.fit(train[FEATURES], train["crashes"])
        predictions[name] = model.predict(test[FEATURES])
    return test, predictions


def percent_found(test, prediction, road_share):
    """Return the % of the year's crashes that are in the top squares."""
    ranked = test.assign(prediction=prediction)
    top = ranked["square_id"].isin(top_squares(ranked, "prediction", road_share))
    return round(100 * test.loc[top, "crashes"].sum() / test["crashes"].sum(), 1)


if __name__ == "__main__":
    table = pd.read_csv(FEATURES_PATH)
    rows = []
    for year in CHECK_YEARS:
        test, predictions = predict_year(table, year)
        for name, prediction in predictions.items():
            row = {"year": year, "model": name}
            for share in [0.05, 0.10, 0.20]:
                percent = round(100 * share)
                row[f"found_{percent}"] = percent_found(test, prediction, share)
            rows.append(row)
    results = pd.DataFrame(rows)
    results.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print(results.to_string(index=False))
