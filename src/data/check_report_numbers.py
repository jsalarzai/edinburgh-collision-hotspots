"""Show the numbers in the report that no other script shows."""

import geopandas as gpd
import pandas as pd
from build_data import OUTPUT_PATH as CRASHES_PATH
from build_hours import OUTPUT_PATH as HOURS_PATH
from build_squares import OUTPUT_PATH as SQUARES_PATH
from build_traffic import OUTPUT_PATH as TRAFFIC_PATH


def traffic_growth(traffic):
    """Return the % change in main road traffic from 2021 to 2025."""
    # Minor roads have no length, so they are not in the sum
    distance = traffic["all_motor_vehicles"] * traffic["link_length_km"]
    total = distance.groupby(traffic["year"]).sum()
    return 100 * (total[2025] / total[2021] - 1)


def rain_agreement(crashes, hours):
    """Count crashes with rain in the police record, and in both sources."""
    police = crashes["weather_conditions"].str.startswith("Rain", na=False)
    uk_time = crashes.loc[police, "date_time"].dt.tz_localize("Europe/London")
    hour = uk_time.dt.tz_convert("UTC").dt.tz_localize(None).dt.floor("h")
    rain = hours.set_index("hour_gmt")["precipitation"] > 0
    return police.sum(), hour.map(rain).sum()


def similarity(squares, distance):
    """Compare each square with the squares at one distance (0 means not similar)."""
    corner = squares["square_id"].str.split("_", expand=True).astype(int)
    count = squares["crashes"].set_axis(pd.MultiIndex.from_frame(corner))
    pairs = []
    for x, y in [(distance, 0), (0, distance)]:
        other = count.reindex([(a + x, b + y) for a, b in count.index])
        pairs.append(pd.DataFrame({"one": count.to_numpy(), "two": other.to_numpy()}))
    return pd.concat(pairs).corr().loc["one", "two"]


if __name__ == "__main__":
    crashes = pd.read_csv(CRASHES_PATH, parse_dates=["date_time"])
    hours = pd.read_csv(HOURS_PATH, parse_dates=["hour_gmt"])
    squares = gpd.read_file(SQUARES_PATH)

    severity = crashes["collision_severity"].value_counts()
    print("Crashes by severity:", severity.to_dict())

    growth = traffic_growth(pd.read_csv(TRAFFIC_PATH))
    print("Main road traffic, change from 2021 to 2025 (%):", round(growth, 1))

    police, both = rain_agreement(crashes, hours)
    print(f"Rain in the police record: {police}. Rain in both sources: {both}")

    quiet = (squares.filter(like="crashes_") == 0).mean() * 100
    print("Squares with no crash in each year (%):", quiet.round(1).tolist())

    print("How similar are squares at each distance?")
    for distance in [500, 1000, 2000, 3000, 4000, 5000, 6000]:
        print(f"  {distance} m: {similarity(squares, distance):.2f}")