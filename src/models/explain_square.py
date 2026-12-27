"""Explain the model's prediction for single squares."""

import numpy as np
import pandas as pd
from final_test import FINAL_MODEL, FINAL_YEAR
from train_models import FEATURES, FEATURES_PATH, PROJECT_FOLDER, make_models

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "square_explanations.csv"
EXAMPLES = {
    "East Princes Street": "325500_673500",
    "City Bypass": "318000_670500",
}


def explain(model, rows):
    """Return how many times each clue moves the prediction up or down."""
    prepare, regression = model[:-1], model[-1]
    # In this model, each clue multiplies the prediction for a typical square
    times = np.exp(prepare.transform(rows[FEATURES]) * regression.coef_)
    return pd.DataFrame(times, columns=FEATURES, index=rows.index)


if __name__ == "__main__":
    table = pd.read_csv(FEATURES_PATH)
    train = table[table["target_year"] < FINAL_YEAR]
    test = table[table["target_year"] == FINAL_YEAR].set_index("square_id")
    model = make_models()[FINAL_MODEL].fit(train[FEATURES], train["crashes"])

    rows = test.loc[list(EXAMPLES.values())]
    result = explain(model, rows)
    result.insert(0, "typical square", np.exp(model[-1].intercept_))
    result["PREDICTION"] = result.prod(axis=1)
    result["past average"] = rows["past_average"]
    result["real crashes"] = rows["crashes"]
    result.index = list(EXAMPLES)
    result.T.round(2).to_csv(OUTPUT_PATH, index_label="clue")

    print("Saved:", OUTPUT_PATH.name)
    print(result.T.round(2).to_string())
