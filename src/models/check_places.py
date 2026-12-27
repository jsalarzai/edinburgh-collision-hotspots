"""Test the models on parts of the city that they have not seen."""

import pandas as pd
from sklearn.model_selection import GroupKFold
from train_models import (
    CHECK_YEARS,
    FEATURES,
    FEATURES_PATH,
    PROJECT_FOLDER,
    make_models,
    percent_found,
)

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "hidden_places.csv"
BLOCK_SIZE = 4000  # Metres
ROAD_FEATURES = ["road_m", "main_road_m", "junctions", "main_traffic"]


def find_block(table):
    """Return the ID of the 4 km block that each square is in."""
    corner = table["square_id"].str.split("_", expand=True).astype(int)
    block = (corner // BLOCK_SIZE).astype(str)
    return block[0] + "_" + block[1]


def predict_hidden(table, year, model, features):
    """Predict each block with a model that has never seen that block."""
    train = table[table["target_year"] < year]
    test = table[table["target_year"] == year]
    prediction = pd.Series(0.0, index=test.index)
    folds = GroupKFold(n_splits=5).split(test, groups=test["block"])
    for _, hidden in folds:
        rows = test.iloc[hidden]
        seen = train[~train["block"].isin(rows["block"])]
        model.fit(seen[features], seen["crashes"])
        prediction[rows.index] = model.predict(rows[features])
    return prediction


if __name__ == "__main__":
    table = pd.read_csv(FEATURES_PATH)
    table["block"] = find_block(table)
    rows = []
    for year in CHECK_YEARS:
        test = table[table["target_year"] == year]
        baseline = {
            "year": year,
            "model": "baseline",
            "all_clues": percent_found(test, test["past_average"], 0.10),
            "only_roads": percent_found(test, test["road_m"], 0.10),
        }
        rows.append(baseline)
        for name, model in make_models().items():
            all_clues = predict_hidden(table, year, model, FEATURES)
            only_roads = predict_hidden(table, year, model, ROAD_FEATURES)
            row = {
                "year": year,
                "model": name,
                "all_clues": percent_found(test, all_clues, 0.10),
                "only_roads": percent_found(test, only_roads, 0.10),
            }
            rows.append(row)
    results = pd.DataFrame(rows)
    results.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Blocks of 4 km:", table["block"].nunique())
    print(results.to_string(index=False))
