"""Draw a map of the crashes in each 500 m square."""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
SQUARES_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_squares_500m.gpkg"
OUTPUT_PATH = PROJECT_FOLDER / "05_results" / "figures" / "hotspot_map_500m.png"

# Each group of squares has a colour. Darker means more crashes
GROUPS = {
    "0": "#ececec",
    "1 to 2": "#b6d5f8",
    "3 to 5": "#6aabf1",
    "6 to 10": "#257de0",
    "11 to 20": "#1757ac",
    "21 to 41": "#0b2f63",
}
EDGES = [-1, 0, 2, 5, 10, 20, 41]


def draw_map(squares):
    """Return a map with one colour for each group of squares."""
    group = pd.cut(squares["crashes"], EDGES, labels=list(GROUPS))
    colours = group.astype(str).map(GROUPS)

    fig, ax = plt.subplots(figsize=(10, 7.5))
    squares.plot(ax=ax, color=colours, edgecolor="white", linewidth=0.5)
    ax.set_axis_off()
    ax.set_title("Recorded injury crashes in Edinburgh, 2021 to 2025", loc="left")

    boxes = [Patch(color=colour, label=name) for name, colour in GROUPS.items()]
    ax.legend(handles=boxes, title="Crashes in 5 years", loc="lower right")

    # A 5 km line, so the reader can judge distance
    left, bottom, _, _ = squares.total_bounds
    ax.plot([left, left + 5000], [bottom, bottom], color="black", linewidth=2)
    ax.text(left, bottom + 250, "5 km")

    ax.text(
        0,
        -0.02,
        "Each square is 500 m wide. Counts are not adjusted for traffic, "
        "so a dark square may be busy rather than dangerous.\n"
        "Data: DfT road safety data. "
        "Contains OS data © Crown copyright and database right 2026.",
        transform=ax.transAxes,
        verticalalignment="top",
        fontsize=8,
    )
    return fig, group


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    fig, group = draw_map(squares)
    fig.savefig(OUTPUT_PATH, dpi=200, bbox_inches="tight")

    print("Saved:", OUTPUT_PATH.name)
    print("Squares in each group:")
    print(group.value_counts(sort=False).to_string())