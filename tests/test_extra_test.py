"""Check that the extra test uses only the right crashes."""

import pandas as pd
from extra_test import add_new_year, keep_first_half


def test_only_edinburgh_from_january_to_june():
    crashes = pd.DataFrame(
        {
            "date": ["01/01/2026", "30/06/2026", "01/07/2026", "05/03/2026"],
            "local_authority_highway_current": [
                "S12000036",
                "S12000036",
                "S12000036",
                "S12000049",
            ],
        }
    )
    assert keep_first_half(crashes).index.tolist() == [0, 1]


def test_new_crashes_go_to_the_right_square():
    squares = pd.DataFrame({"square_id": ["325500_673500", "326000_673500"]})
    crashes = pd.DataFrame(
        {
            "location_easting_osgr": [325510, 325999],
            "location_northing_osgr": [673500, 673999],
        }
    )
    assert add_new_year(squares, crashes)["crashes_2026"].tolist() == [2, 0]