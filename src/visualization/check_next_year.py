"""Check if the hotspots of one year are still hotspots the next year."""

from pathlib import Path

import geopandas as gpd
import pandas as pd
from map_hotspots import SQUARES_PATH, top_squares

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "tables" / "next_year.csv"

# 2025 is not here, because we keep it for the final test
YEARS = [2021, 2022, 2023, 2024]


def compare_years(squares, year):
    """Follow the hotspots of one year into the next year."""
    now, later = f"crashes_{year}", f"crashes_{year + 1}"
    hotspots = top_squares(squares, now)
    still = hotspots & top_squares(squares, later)
    rows = squares[squares["square_id"].isin(hotspots)]
    return {
        "year": year,
        "hotspots": len(hotspots),
        "still_next_year": len(still),
        "percent": round(100 * len(still) / len(hotspots)),
        "crashes_now": rows[now].sum(),
        "crashes_next_year": rows[later].sum(),
    }


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    table = pd.DataFrame([compare_years(squares, year) for year in YEARS[:-1]])
    table.to_csv(OUTPUT_PATH, index=False)

    top_lists = [top_squares(squares, f"crashes_{year}") for year in YEARS]
    always = set.intersection(*top_lists)

    print("Saved:", OUTPUT_PATH.name)
    print(table.to_string(index=False))
    print("Hotspots in all four years:", len(always))
