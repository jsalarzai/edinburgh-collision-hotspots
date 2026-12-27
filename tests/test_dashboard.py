"""Check the dashboard tables, and that every page opens."""

from pathlib import Path

import pandas as pd
import pytest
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


@pytest.mark.parametrize(
    "page", ["where_to_look.py", "when_crashes_happen.py", "how_to_read.py"]
)
def test_each_page_opens_and_shows_the_warning(page):
    app = AppTest.from_file(str(APP_PATH), default_timeout=30).run()
    app.switch_page(f"views/{page}").run()
    assert not app.exception
    assert len(app.title) == 1
    assert "Some are missing" in app.sidebar.warning[0].value
