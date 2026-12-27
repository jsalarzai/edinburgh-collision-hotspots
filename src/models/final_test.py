"""Test the final model on 2025. Run this once, after all the choices are made."""

import numpy as np
import pandas as pd
from train_models import (
    FEATURES,
    FEATURES_PATH,
    PROJECT_FOLDER,
    make_models,
    top_squares,
)

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "final_test.csv"
FINAL_MODEL = "count regression"
FINAL_YEAR = 2025
REPEATS = 2000


def predict_final(table, year):
    """Train on all the years before, then predict the final year."""
    train = table[table["target_year"] < year]
    test = table[table["target_year"] == year].reset_index(drop=True)
    model = make_models()[FINAL_MODEL].fit(train[FEATURES], train["crashes"])
    return test.assign(model=model.predict(test[FEATURES]))


def find_top(test, columns):
    """Mark the top squares for each way of ranking."""
    return {
        name: test["square_id"].isin(top_squares(test, name)).to_numpy()
        for name in columns
    }


def repeat_test(crashes, tops):
    """Return the % found in many copies of the city, made by random choice."""
    random = np.random.default_rng(0)
    results = []
    for _ in range(REPEATS):
        # Each copy has the same number of squares, but some appear twice or never
        copy = random.integers(0, len(crashes), len(crashes))
        total = crashes[copy].sum()
        found = {name: crashes[copy][top[copy]].sum() for name, top in tops.items()}
        results.append({name: 100 * count / total for name, count in found.items()})
    return pd.DataFrame(results)


def summarise(test, columns):
    """Return each result with its 95% range."""
    crashes = test["crashes"].to_numpy()
    tops = find_top(test, columns)
    repeats = repeat_test(crashes, tops)
    repeats["model minus average"] = repeats["model"] - repeats["past_average"]

    table = pd.DataFrame(
        {"crashes": {n: crashes[top].sum() for n, top in tops.items()}}
    )
    table.loc["model minus average"] = table.loc["model"] - table.loc["past_average"]
    table["found_10"] = 100 * table["crashes"] / crashes.sum()
    table["low"] = repeats.quantile(0.025)
    table["high"] = repeats.quantile(0.975)
    return table.round(1)


if __name__ == "__main__":
    test = predict_final(pd.read_csv(FEATURES_PATH), FINAL_YEAR)
    results = summarise(test, ["last_year", "past_average", "model"])
    results.to_csv(OUTPUT_PATH, index_label="method")

    print("Saved:", OUTPUT_PATH.name)
    print("Final test year:", FINAL_YEAR)
    print("Crashes in that year:", test["crashes"].sum())
    print(results.to_string())
