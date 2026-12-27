"""Give each square a likely range for next year's crashes."""

import geopandas as gpd
import pandas as pd
from baselines import FIRST_YEAR, SQUARES_PATH, TEST_YEARS
from scipy.stats import nbinom
from train_models import PROJECT_FOLDER

OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "range_check.csv"


def likely_range(squares, year):
    """Return the past average and a 90% range, using only the years before."""
    past = [f"crashes_{y}" for y in range(FIRST_YEAR, year)]
    total = squares[past].sum(axis=1)

    # What we expect for the road length, and how different the squares are
    expected = total.sum() / squares["road_m"].sum() * squares["road_m"]
    spread = ((total - expected) ** 2 - expected).sum() / (expected**2).sum()

    # Mix the square's own crashes with what we expect for its road length
    size = 1 / spread + total
    rate = (1 / (spread * expected) + 1) * len(past)
    chance = rate / (rate + 1)
    return pd.DataFrame(
        {
            "square_id": squares["square_id"],
            "past_average": total / len(past),
            "low": nbinom.ppf(0.05, size, chance).astype(int),
            "high": nbinom.ppf(0.95, size, chance).astype(int),
            "real": squares.get(f"crashes_{year}"), 
        }
    )


def percent_inside(ranges):
    """Return the % of squares where the real number is inside the range."""
    inside = ranges["real"].between(ranges["low"], ranges["high"])
    return round(100 * inside.mean(), 1)


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    rows = []
    for year in TEST_YEARS:
        ranges = likely_range(squares, year)
        busy = ranges.nlargest(50, "past_average")
        rows.append(
            {
                "year": year,
                "all_squares": percent_inside(ranges),
                "busiest_50": percent_inside(busy),
            }
        )
    check = pd.DataFrame(rows)
    check.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Squares with the real number inside the 90% range (%):")
    print(check.to_string(index=False))
    print()
    print("The five highest squares, predicted for 2025:")
    print(ranges.nlargest(5, "past_average").round(1).to_string(index=False))