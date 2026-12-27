"""Check if there are more crashes in wet hours than in dry hours."""

from pathlib import Path

import numpy as np
import pandas as pd
import statsmodels.api as sm
import statsmodels.formula.api as smf

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
HOURS_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_hours.csv"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "weather_effect.csv"


def load_hours():
    """Load the hours, and add wet or dry and the UK clock time."""
    hours = pd.read_csv(HOURS_PATH, parse_dates=["hour_gmt"])
    uk_time = hours["hour_gmt"].dt.tz_localize("UTC").dt.tz_convert("Europe/London")
    hours["wet"] = (hours["precipitation"] > 0).astype(int)
    hours["hour"] = uk_time.dt.hour
    hours["weekday"] = uk_time.dt.day_name()
    hours["month"] = uk_time.dt.month
    hours["year"] = uk_time.dt.year
    return hours


def wet_effect(hours, formula):
    """Return wet compared with dry (1 means no difference) and its 95% range."""
    model = smf.glm(formula, hours, family=sm.families.Poisson()).fit()
    low, high = np.exp(model.conf_int().loc["wet"])
    return {
        "wet_vs_dry": round(np.exp(model.params["wet"]), 2),
        "low": round(low, 2),
        "high": round(high, 2),
    }


def compare_pairs(hours):
    """Compare each wet hour with the same hour one week before, if it was dry."""
    week_before = hours[["wet", "crashes"]].shift(7 * 24)
    pairs = (hours["wet"] == 1) & (week_before["wet"] == 0)
    wet = hours.loc[pairs, "crashes"].sum()
    dry = week_before.loc[pairs, "crashes"].sum()
    return pairs.sum(), wet, int(dry)


if __name__ == "__main__":
    hours = load_hours()
    time = "C(hour) + C(weekday) + C(month) + C(year)"
    table = pd.DataFrame(
        {
            "Rain only": wet_effect(hours, "crashes ~ wet"),
            "Rain and time": wet_effect(hours, f"crashes ~ wet + {time}"),
        }
    ).T
    table.to_csv(OUTPUT_PATH, index_label="model")

    print("Saved:", OUTPUT_PATH.name)
    print(table)
    print()
    number, wet, dry = compare_pairs(hours)
    print("Pairs one week apart:", number)
    print("Crashes in the wet hours:", wet)
    print("Crashes in the dry hours:", dry)
