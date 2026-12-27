"""Check the table of features and the rules for a fair test."""

import pandas as pd
import pytest
from check_places import find_block, predict_hidden
from final_test import predict_final
from train_models import CHECK_YEARS, FEATURES, FEATURES_PATH, make_models


@pytest.fixture(scope="module")
def table():
    """Load the saved table of features."""
    return pd.read_csv(FEATURES_PATH)


def test_one_row_per_square_and_year(table):
    assert len(table) == 975 * 4
    assert not table.duplicated(["square_id", "target_year"]).any()
    assert table.notna().all().all()


def test_past_average_uses_only_earlier_years(table):
    squares = table.pivot(index="square_id", columns="target_year")
    average = squares["past_average"]
    # The 2024 average holds 2021, 2022 and 2023, so 2023 is the only new year
    new_year = average[2024] * 3 - average[2023] * 2
    assert new_year.to_numpy() == pytest.approx(squares["crashes"][2023].to_numpy())


def test_final_year_is_not_used_before_the_final_test():
    assert 2025 not in CHECK_YEARS
    assert "crashes" not in FEATURES


def test_final_model_never_sees_the_answers(table):
    before = predict_final(table, 2025)["model"]
    changed = table.copy()
    changed.loc[changed["target_year"] == 2025, "crashes"] = 999
    assert predict_final(changed, 2025)["model"].equals(before)


def test_hidden_places_stay_hidden(table):
    table = table.assign(block=find_block(table))
    model = make_models()["count regression"]
    before = predict_hidden(table, 2024, model, FEATURES)
    # Change the answers in one block. Its own predictions must not change
    block = table["block"] == table.loc[0, "block"]
    changed = table.copy()
    changed.loc[block, "crashes"] = 999
    after = predict_hidden(changed, 2024, model, FEATURES)
    rows = before.index[block[before.index]]
    assert after[rows].equals(before[rows])
