"""Check that the hourly weather and crash table is correct."""

import pandas as pd
import pytest
from build_hours import build_hours, count_crashes_per_hour


@pytest.fixture(scope="module")
def hours():
    """Build the table once and share it with every test."""
    return build_hours()


def test_every_hour_appears_once(hours):
    assert hours["hour_gmt"].is_unique
    assert (hours["hour_gmt"].diff().dropna() == pd.Timedelta(hours=1)).all()


def test_no_crashes_lost(hours):
    assert hours["crashes"].sum() == 2389


def test_no_weather_missing(hours):
    assert hours.notna().all().all()


def test_summer_time_becomes_gmt():
    crashes = pd.DataFrame(
        {"date_time": pd.to_datetime(["2025-01-10 17:50", "2025-07-10 17:50"])}
    )
    counts = count_crashes_per_hour(crashes)
    assert counts["hour_gmt"].dt.hour.tolist() == [17, 16]
    