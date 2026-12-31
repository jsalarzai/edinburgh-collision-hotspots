"""Check the squares, the hotspot lists and the baselines."""

import build_grid
import geopandas as gpd
import pytest
from baselines import make_baselines
from map_hotspots import MAPS, SQUARES_PATH, top_squares


@pytest.fixture(scope="module")
def squares():
    """Load the saved squares with their crash counts."""
    return gpd.read_file(SQUARES_PATH)


def test_no_road_is_lost(squares):
    roads = gpd.read_file(build_grid.ROADS_PATH)
    assert squares["road_m"].sum() == pytest.approx(roads.length.sum(), rel=0.001)


def test_each_crash_is_counted_once(squares):
    years = [f"crashes_{year}" for year in range(2021, 2026)]
    assert squares["square_id"].is_unique
    assert squares["crashes"].sum() == 2386
    assert (squares[years].sum(axis=1) == squares["crashes"]).all()


def test_top_squares_hold_at_most_10_percent_of_road(squares):
    top = squares["square_id"].isin(top_squares(squares, "crashes"))
    share = squares.loc[top, "road_m"].sum() / squares["road_m"].sum()
    assert 0.09 < share <= 0.10


def test_maps_do_not_show_very_small_numbers():
    for item in MAPS:
        assert item["names"][0] == "fewer than 3"
        assert item["edges"][1] == 2


def test_baselines_do_not_use_the_test_year(squares):
    before = make_baselines(squares, 2025)
    changed = squares.assign(crashes_2025=999)
    after = make_baselines(changed, 2025)
    for name in before:
        assert before[name].equals(after[name])
