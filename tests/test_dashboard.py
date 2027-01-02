"""Check the dashboard tables, and that every page opens."""

from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest
import streamlit as st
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


def test_a_street_name_shows_the_details_and_the_reasons():
    app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
    names = app.selectbox[0].options
    assert len(names) == len(set(names)) == 975
    assert app.header[-1].value == "The 46 places to look at first"
    assert len(app.table[-1].value) == 46

    app.selectbox[0].set_value("Princes Street, South Bridge")
    app.radio[0].set_value("Machine learning").run()
    assert not app.exception
    assert app.header[0].value == "Princes Street, South Bridge"
    assert app.header[-1].value == "The 45 places to look at first"
    assert app.table[0].value["Reason"].iloc[0] == "Past crashes here"

    # We do not know the traffic here, so the last reason must say that
    app.selectbox[0].set_value("Princes Street, The Mound").run()
    assert "No main road" in app.table[0].value["Reason"].iloc[-1]


def test_a_click_on_the_map_fills_the_search_box(monkeypatch):
    # A test cannot click on a map, so a button takes its place
    def fake_map(deck, on_select, **options):
        st.button("Click on Princes Street", on_click=on_select)

    monkeypatch.setattr("streamlit.pydeck_chart", fake_map)
    app = AppTest.from_file(str(APP_PATH), default_timeout=30)
    objects = {"squares": [{"streets": "Princes Street, South Bridge"}]}
    app.session_state["map"] = SimpleNamespace(
        selection=SimpleNamespace(objects=objects)
    )
    app.run()
    app.button[0].click().run()
    assert app.selectbox[0].value == "Princes Street, South Bridge"


@pytest.mark.parametrize(
    "page", ["where_to_look.py", "when_crashes_happen.py", "how_to_read.py"]
)
def test_each_page_opens_and_shows_the_warning(page):
    app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
    app.switch_page(f"views/{page}").run()
    assert not app.exception
    assert len(app.title) == 1
    assert "Some are missing" in app.sidebar.warning[0].value
    # A phone hides the side menu, so each page says it too
    assert any("Some are missing" in text.value for text in app.main.markdown)
