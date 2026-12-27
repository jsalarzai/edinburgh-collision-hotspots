"""Count the crashes by hour, by day and time, and by month, for the dashboard."""

from pathlib import Path

import pandas as pd

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
CRASHES_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_crashes.csv"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "dashboard_times.csv"
SMALL = 3


def count_times(crashes):
    """Return the three counts in one table."""
    when = crashes["date_time"].dt
    views = {
        "hour": pd.DataFrame({"day": "all days", "time": when.hour}),
        # Three hours together, because single hours of one day are too small
        "day and time": pd.DataFrame(
            {"day": when.day_name(), "time": when.hour // 3 * 3}
        ),
        "month": pd.DataFrame({"day": "all days", "time": when.month}),
    }
    counts = {name: view.value_counts() for name, view in views.items()}
    table = pd.concat(counts, names=["view"]).rename("crashes")
    return table.sort_index().reset_index()


def hide_small(table):
    """Leave the very small counts empty."""
    crashes = table["crashes"].astype("Int64")
    return table.assign(crashes=crashes.where(crashes >= SMALL))


if __name__ == "__main__":
    crashes = pd.read_csv(CRASHES_PATH, parse_dates=["date_time"])
    table = count_times(crashes)
    hide_small(table).to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Rows and crashes in each view:")
    print(table.groupby("view")["crashes"].agg(["size", "sum"]).to_string())

    hours = table[table["view"] == "hour"].set_index("time")["crashes"]
    print()
    busy = hours.loc[16:18].sum()  # The hours that start at 4, 5 and 6 pm
    print("Crashes from 4 pm to 7 pm:", busy)
    print("Part of all crashes (%):", round(100 * busy / hours.sum()))
