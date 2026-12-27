"""Show which clues the final model needs most."""

import numpy as np
import pandas as pd
from final_test import FINAL_MODEL, FINAL_YEAR
from train_models import (
    FEATURES,
    FEATURES_PATH,
    PROJECT_FOLDER,
    make_models,
    percent_found,
)

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "clue_importance.csv"
REPEATS = 50
GROUPS = {
    "ALL past crash clues": ["last_year", "past_average", "nearby_average"],
    "ALL road clues": ["road_m", "main_road_m", "junctions"],
}


def points_lost(model, test, clues):
    """Shuffle some clues between the squares, and return the points lost."""
    normal = percent_found(test, model.predict(test[FEATURES]), 0.10)
    random = np.random.default_rng(0)
    scores = []
    for _ in range(REPEATS):
        shuffled = test[FEATURES].copy()
        order = random.permutation(len(test))
        shuffled[clues] = shuffled[clues].to_numpy()[order]
        scores.append(percent_found(test, model.predict(shuffled), 0.10))
    return round(normal - np.mean(scores), 1)


if __name__ == "__main__":
    table = pd.read_csv(FEATURES_PATH)
    train = table[table["target_year"] < FINAL_YEAR]
    test = table[table["target_year"] == FINAL_YEAR]
    model = make_models()[FINAL_MODEL].fit(train[FEATURES], train["crashes"])

    clues = {name: [name] for name in FEATURES} | GROUPS
    lost = {name: points_lost(model, test, clue) for name, clue in clues.items()}
    results = pd.Series(lost, name="points_lost").sort_values(ascending=False)
    results.to_csv(OUTPUT_PATH, index_label="clue")

    print("Saved:", OUTPUT_PATH.name)
    print(results.to_string())
