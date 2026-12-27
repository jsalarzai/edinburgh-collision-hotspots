"""Build a table with one row per hour: the weather and the number of crashes."""

from pathlib import Path

import pandas as pd
from build_data import clean_crashes

DATA_FOLDER = Path(__file__).resolve().parents[2] / "01_data"
WEATHER_PATH = DATA_FOLDER / "external" / "edinburgh_weather_hourly.csv"
OUTPUT_PATH = DATA_FOLDER / "processed" / "edinburgh_hours.csv"


def load_weather():
    """Load the weather and label each row with the start of its hour."""
    weather = pd.read_csv(WEATHER_PATH, parse_dates=["time_gmt"])
    weather = weather.rename(columns={"time_gmt": "hour_gmt"})
    # The rain at 18:00 fell between 17:00 and 18:00, so that hour starts at 17:00
    weather["hour_gmt"] = weather["hour_gmt"] - pd.Timedelta(hours=1)
    return weather[weather["hour_gmt"] >= "2021-01-01"]


def count_crashes_per_hour(crashes):
    """Change UK clock time to GMT, then count the crashes in each hour."""
    uk_time = crashes["date_time"].dt.tz_localize("Europe/London")
    gmt_time = uk_time.dt.tz_convert("UTC").dt.tz_localize(None)
    hours = gmt_time.dt.floor("h").rename("hour_gmt")
    return crashes.groupby(hours).size().rename("crashes").reset_index()


def build_hours():
    """Return one row per hour, including the hours with no crashes."""
    counts = count_crashes_per_hour(clean_crashes())
    hours = load_weather().merge(
        counts, on="hour_gmt", how="left", validate="one_to_one"
    )
    hours["crashes"] = hours["crashes"].fillna(0).astype(int)
    return hours


if __name__ == "__main__":
    hours = build_hours()
    hours.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Hours:", len(hours))
    print("Crashes:", hours["crashes"].sum())
    print("Hours with no crash:", (hours["crashes"] == 0).sum())
    print("Most crashes in one hour:", hours["crashes"].max())
