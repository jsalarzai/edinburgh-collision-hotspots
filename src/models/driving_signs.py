"""Find when crashes more often show signs that a driver lost control."""

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
sys.path.append(str(PROJECT_FOLDER / "src" / "data"))

from decode import VEHICLE_CODES, decode
from load_data import load_edinburgh

CRASHES_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_crashes.csv"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "driving_signs.csv"

# Codes 9, 99 and -1 mean unknown, so they do not count as a sign
SIGNS = {
    "skidding_and_overturning": range(1, 6),
    "vehicle_leaving_carriageway": range(1, 9),
    "hit_object_off_carriageway": range(1, 12),
}
MOTORCYCLE = "Motorcycle"
MOTOR_VEHICLES = ["Car or taxi", "Van or lorry", "Bus or coach", MOTORCYCLE]
CONDITIONS = {
    "night": "Midnight to 6 am",
    "slippery": "Wet or icy road",
    "fast_road": "Speed limit 40 mph or more",
    "no_junction": "Away from junctions",
    "weekend": "Saturday or Sunday",
}


def find_signs(vehicles, types=MOTOR_VEHICLES):
    """Say for each crash if any motor vehicle showed a sign of lost control."""
    motor = vehicles[vehicles["vehicle_type"].isin(types)]
    signs = pd.DataFrame(
        {column: motor[column].isin(codes) for column, codes in SIGNS.items()}
    )
    return signs.any(axis=1).groupby(motor["collision_index"]).any()


def add_conditions(crashes):
    """Describe each crash with five yes or no questions (1 means yes)."""
    crashes = crashes.dropna(
        subset=["road_surface_conditions", "speed_limit", "junction_detail"]
    )
    time = crashes["date_time"].dt
    # The data puts roundabouts in the same group as "not at a junction"
    no_junction = crashes["junction_detail"].str.startswith("Not at")
    no_junction &= crashes["road_type"] != "Roundabout"
    return crashes.assign(
        night=(time.hour < 6).astype(int),
        slippery=(crashes["road_surface_conditions"] != "Dry").astype(int),
        fast_road=(crashes["speed_limit"] >= 40).astype(int),
        no_junction=no_junction.astype(int),
        weekend=(time.day_of_week >= 5).astype(int),
    )


def compare(table):
    """Compare yes with no for each question, alone and with the others equal."""
    formula = "lost_control ~ " + " + ".join(CONDITIONS)
    model = smf.glm(formula, table, family=sm.families.Poisson())
    # The answer is only yes or no, so use ranges that allow for that
    result = model.fit(cov_type="HC1")
    ranges = np.exp(result.conf_int())
    rows = []
    for name, label in CONDITIONS.items():
        percent = table.groupby(name)["lost_control"].mean() * 100
        rows.append(
            {
                "condition": label,
                "crashes": table[name].sum(),
                "percent_yes": round(percent[1], 1),
                "percent_no": round(percent[0], 1),
                "times": round(np.exp(result.params[name]), 2),
                "low": round(ranges.loc[name, 0], 2),
                "high": round(ranges.loc[name, 1], 2),
            }
        )
    return pd.DataFrame(rows)


if __name__ == "__main__":
    _, vehicles, _ = load_edinburgh()
    vehicles = decode(vehicles, VEHICLE_CODES)
    crashes = pd.read_csv(
        CRASHES_PATH, parse_dates=["date_time"], dtype={"collision_index": str}
    )
    crashes = add_conditions(crashes).set_index("collision_index")

    signs = find_signs(vehicles)
    table = crashes.join(signs.astype(int).rename("lost_control"), how="inner")
    result = compare(table)
    result.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Crashes with a motor vehicle:", len(signs))
    print("With signs of lost control:", signs.sum())
    print("Crashes with all the details:", len(table))
    print()
    print(result.to_string(index=False))

    # A motorcycle can fall over because another vehicle hit it
    others = [name for name in MOTOR_VEHICLES if name != MOTORCYCLE]
    signs = find_signs(vehicles, others)
    table = crashes.join(signs.astype(int).rename("lost_control"), how="inner")
    print()
    print("Same check without motorcycles:", signs.sum(), "of", len(signs))
    print(compare(table)[["condition", "times", "low", "high"]].to_string(index=False))
