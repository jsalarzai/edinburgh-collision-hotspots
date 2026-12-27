"""Draw a smooth density map and compare it with the 500 m squares."""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from map_hotspots import top_squares
from matplotlib.colors import LinearSegmentedColormap
from scipy.ndimage import gaussian_filter

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
DATA_FOLDER = PROJECT_FOLDER / "01_data" / "processed"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "figures" / "density_map.png"

CELL = 50  # Size of the small cells in metres
SPREAD = 250  # How far each crash is spread, in metres
BLUES = LinearSegmentedColormap.from_list(
    "blues", ["#ffffff", "#b6d5f8", "#6aabf1", "#257de0", "#1757ac", "#0b2f63"]
)


def make_density(crashes, bounds):
    """Return crashes per square km, after spreading each crash around its place."""
    left, bottom, right, top = bounds
    counts, _, _ = np.histogram2d(
        crashes["location_northing_osgr"],
        crashes["location_easting_osgr"],
        bins=[np.arange(bottom, top + 1, CELL), np.arange(left, right + 1, CELL)],
    )
    cell_area_km2 = (CELL / 1000) ** 2
    return gaussian_filter(counts, sigma=SPREAD / CELL) / cell_area_km2


def average_by_square(density, squares, size=500):
    """Return the average density inside each 500 m square."""
    left, bottom, _, _ = squares.total_bounds
    n = size // CELL
    rows, columns = density.shape
    blocks = density.reshape(rows // n, n, columns // n, n).mean(axis=(1, 3))
    corners = squares.bounds
    row = ((corners["miny"] - bottom) // size).astype(int)
    column = ((corners["minx"] - left) // size).astype(int)
    return blocks[row, column]


def draw_map(density, roads, bounds):
    """Return the density map with the main roads on top."""
    left, bottom, right, top = bounds
    fig, ax = plt.subplots(figsize=(10, 7.5))
    image = ax.imshow(
        density, origin="lower", extent=[left, right, bottom, top], cmap=BLUES
    )
    main_roads = roads[roads["road_function"].isin(["Motorway", "A Road"])]
    main_roads.plot(ax=ax, color="#8a8a8a", linewidth=0.4)
    ax.set_axis_off()
    ax.set_title("Density of recorded injury crashes, 2021 to 2025", loc="left")
    fig.colorbar(image, ax=ax, shrink=0.6, label="Crashes per square km in 5 years")

    ax.plot([left, left + 5000], [bottom, bottom], color="black", linewidth=2)
    ax.text(left, bottom + 250, "5 km")
    ax.text(
        0,
        -0.02,
        "Each crash is spread smoothly over about 250 m. Grey lines are main roads. "
        "Counts are not adjusted for traffic.\n"
        "Data: DfT road safety data. "
        "Contains OS data © Crown copyright and database right 2026.",
        transform=ax.transAxes,
        verticalalignment="top",
        fontsize=8,
    )
    return fig


if __name__ == "__main__":
    squares = gpd.read_file(DATA_FOLDER / "edinburgh_squares_500m.gpkg")
    roads = gpd.read_file(DATA_FOLDER / "edinburgh_roads.gpkg")
    crashes = pd.read_csv(DATA_FOLDER / "edinburgh_crashes.csv")

    density = make_density(crashes, squares.total_bounds)
    fig = draw_map(density, roads, squares.total_bounds)
    fig.savefig(OUTPUT_PATH, dpi=200, bbox_inches="tight")

    squares["density"] = average_by_square(density, squares)
    count_top = top_squares(squares, "crashes")
    density_top = top_squares(squares, "density")

    print("Saved:", OUTPUT_PATH.name)
    print("Highest density, crashes per square km:", round(density.max()))
    print("Top squares by count:", len(count_top))
    print("Top squares by density:", len(density_top))
    print("In both lists:", len(count_top & density_top))
