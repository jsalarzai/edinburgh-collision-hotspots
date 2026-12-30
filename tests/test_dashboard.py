"""Check the dashboard tables, and that every page opens."""

from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest
from predict_next_year import REASONS
from streamlit.testing.v1 import AppTest

PROJECT_FOLDER = Path(__file__).resolve().parents[1]
TABLES_FOLDER = PROJECT_FOLDER / "05_results" / "tables"
APP_PATH = PROJECT_FOLDER / "03_dashboard" / "app.py"


def test_small_numbers_are_hidden():
    squares = pd.read_csv(TABLES_FOLDER / "dashboard_squares.csv")
    for column in ["crashes", "fatal_or_serious"]:
        shown = squares.loc[squares[column] != "fewer than 3", column]
        assert (shown.astype(int) >= 3).all()
    # The average must not give away a hidden number
    hidden = squares["crashes"] == "fewer than 3"
    assert squares.loc[hidden, "past_average"].isna().all()

    times = pd.read_csv(TABLES_FOLDER / "dashboard_times.csv")
    assert times["crashes"].min() >= 3


def test_each_place_to_look_at_first_has_a_range():
    squares = pd.read_csv(TABLES_FOLDER / "dashboard_squares.csv")
    first = squares[squares["look_first"]]
    assert len(first) == 46
    assert first["likely_next_year"].str.contains(" to ").all()


def test_model_list_has_reasons_and_hides_small_numbers():
    squares = pd.read_csv(TABLES_FOLDER / "dashboard_squares.csv")
    model = pd.read_csv(TABLES_FOLDER / "dashboard_model.csv")
    table = squares.merge(model, on="square_id", validate="one_to_one")
    assert table["model_first"].sum() == 45
    assert (table["look_first"] & table["model_first"]).sum() == 38

    hidden = table["crashes"] == "fewer than 3"
    assert table.loc[hidden, ["model_number", *REASONS]].isna().all(axis=None)
    # All the reasons together must give the model's number
    shown = table[~hidden]
    typical = shown["model_number"] / shown[list(REASONS)].prod(axis=1)
    assert typical.between(0.32, 0.36).all()


def test_the_model_list_opens_and_a_click_shows_the_reasons(monkeypatch):
    # Act as if a person clicked on the square with Princes Street
    objects = {"squares": [{"square_id": "325500_673500"}]}
    click = SimpleNamespace(selection=SimpleNamespace(objects=objects))
    monkeypatch.setattr("streamlit.pydeck_chart", lambda *args, **options: click)

    app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
    assert app.subheader[-1].value == "The 46 places to look at first"
    app.radio[0].set_value("Machine learning").run()
    assert not app.exception
    assert app.subheader[-1].value == "The 45 places to look at first"
    assert app.dataframe[0].value["Reason"].iloc[0] == "Past crashes here"


@pytest.mark.parametrize(
    "page", ["where_to_look.py", "when_crashes_happen.py", "how_to_read.py"]
)
def test_each_page_opens_and_shows_the_warning(page):
    app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
    app.switch_page(f"views/{page}").run()
    assert not app.exception
    assert len(app.title) == 1
    assert "Some are missing" in app.sidebar.warning[0].value
