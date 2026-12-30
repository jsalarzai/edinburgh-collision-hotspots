"""Check the rules for signs of lost control."""

import pandas as pd
from driving_signs import add_conditions, find_signs


def test_only_motor_vehicles_with_known_signs_count():
    vehicles = pd.DataFrame(
        [
            # A car skidded, a bicycle fell, the code is unknown, a van hit a wall
            ["A", "Car or taxi", 1, 0, 0],
            ["B", "Bicycle", 5, 0, 0],
            ["B", "Car or taxi", 0, 0, 0],
            ["C", "Car or taxi", 9, 9, 99],
            ["D", "Car or taxi", 0, 0, 0],
            ["D", "Van or lorry", 0, 7, 11],
        ],
        columns=[
            "collision_index",
            "vehicle_type",
            "skidding_and_overturning",
            "vehicle_leaving_carriageway",
            "hit_object_off_carriageway",
        ],
    )
    signs = find_signs(vehicles)
    assert signs.to_dict() == {"A": True, "B": False, "C": False, "D": True}


def test_conditions_are_yes_or_no():
    crashes = pd.DataFrame(
        {
            "date_time": pd.to_datetime(["2025-06-07 05:59", "2025-06-09 06:00"]),
            "road_surface_conditions": ["Wet or damp", "Dry"],
            "speed_limit": [40, 30],
            "junction_detail": ["Not at a junction, or roundabout"] * 2,
            "road_type": ["Single carriageway", "Roundabout"],
        }
    )
    questions = ["night", "slippery", "fast_road", "no_junction", "weekend"]
    result = add_conditions(crashes)[questions]
    assert result.iloc[0].tolist() == [1, 1, 1, 1, 1]
    assert result.iloc[1].tolist() == [0, 0, 0, 0, 0]
