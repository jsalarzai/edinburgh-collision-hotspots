"""Download hourly weather for Edinburgh and save it as a file."""

import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd

OUTPUT_PATH = (
    Path(__file__).resolve().parents[2]
    / "01_data"
    / "external"
    / "edinburgh_weather_hourly.csv"
)

URL = "https://archive-api.open-meteo.com/v1/archive"
SETTINGS = {
    "latitude": 55.95,
    "longitude": -3.19,
    "start_date": "2021-01-01",
    "end_date": "2025-12-31",
    "hourly": "temperature_2m,precipitation,snowfall,wind_speed_10m,wind_gusts_10m",
    "models": "era5",
    "timezone": "GMT",
}


def download_weather():
    """Return one row per hour, with times in GMT."""
    with urlopen(f"{URL}?{urlencode(SETTINGS)}", timeout=60) as response:
        data = json.load(response)
    weather = pd.DataFrame(data["hourly"]).rename(columns={"time": "time_gmt"})
    weather["time_gmt"] = pd.to_datetime(weather["time_gmt"])
    return weather


if __name__ == "__main__":
    weather = download_weather()
    weather.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Hours:", len(weather))
    print("Missing values:", weather.isna().sum().sum())
    print("First hour:", weather["time_gmt"].min())
    print("Last hour: ", weather["time_gmt"].max())
    print("Hours with rain or snow:", (weather["precipitation"] > 0).sum())
