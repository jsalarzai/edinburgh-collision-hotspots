"""Check the explanations, the likely ranges and the fairness groups."""

import geopandas as gpd
import numpy as np
import pandas as pd
import pytest
from baselines import SQUARES_PATH
from check_fairness import find_groups
from explain_square import explain
from final_test import FINAL_MODEL, FINAL_YEAR
from likely_range import likely_range
from train_models import FEATURES, FEATURES_PATH, make_models


def test_clues_multiply_to_the_prediction():
    table = pd.read_csv(FEATURES_PATH)
    train = table[table["target_year"] < FINAL_YEAR]
    test = table[table["target_year"] == FINAL_YEAR]
    model = make_models()[FINAL_MODEL].fit(train[FEATURES], train["crashes"])

    typical = np.exp(model[-1].intercept_)
    result = typical * explain(model, test).prod(axis=1)
    assert result.to_numpy() == pytest.approx(model.predict(test[FEATURES]))


def test_ranges_do_not_use_the_year_they_predict():
    squares = gpd.read_file(SQUARES_PATH)
    columns = ["past_average", "low", "high"]
    before = likely_range(squares, 2025)[columns]
    after = likely_range(squares.assign(crashes_2025=999), 2025)[columns]
    assert before.equals(after)
    assert (before["low"] <= before["high"]).all()


def test_deprivation_is_never_a_clue():
    assert not any("depriv" in name for name in FEATURES)


def test_each_square_gets_the_group_of_its_middle_postcode():
    postcodes = pd.DataFrame(
        {
            "easting": [325510, 325600, 325999, 326000],
            "northing": [673500, 673700, 673999, 673500],
            "deprivation_rank": [10, 1395, 6000, 1396],
        }
    )
    groups = find_groups(postcodes)
    assert groups["325500_673500"] == "1 (most deprived)"
    assert groups["326000_673500"] == "2"
