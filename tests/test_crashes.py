"""Check that the clean Edinburgh crash table is correct."""

import pytest
from build_data import clean_crashes


@pytest.fixture(scope="module")
def crashes():
    """Build the table once and share it with every test."""
    return clean_crashes()


def test_one_row_per_crash(crashes):
    assert len(crashes) == 2389
    assert crashes["collision_index"].is_unique


def test_no_casualties_lost(crashes):
    hurt = crashes.filter(like="hurt_").sum(axis=1)
    assert (hurt == crashes["number_of_casualties"]).all()


def test_dates_are_valid(crashes):
    assert crashes["date_time"].notna().all()
    assert crashes["date_time"].dt.year.between(2021, 2025).all()


def test_locations_are_near_edinburgh(crashes):
    assert crashes["location_easting_osgr"].between(309000, 333000).all()
    assert crashes["location_northing_osgr"].between(664000, 681000).all()
