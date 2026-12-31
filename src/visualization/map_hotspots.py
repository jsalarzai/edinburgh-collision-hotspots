"""Draw maps of the crashes in each 500 m square."""

from pathlib import Path

import geopandas as gpd
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.patches import Patch

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
SQUARES_PATH = PROJECT_FOLDER / "01_data" / "processed" / "edinburgh_squares_500m.gpkg"
FIGURES_FOLDER = PROJECT_FOLDER / "05_results" / "figures"

# From very few crashes (grey) to the most crashes (dark blue)
COLOURS = ["#d0d0d0", "#6aabf1", "#257de0", "#1757ac", "#0b2f63"]

# Very small numbers share one group, so that no single person's crash can be seen
MAPS = [
    {
        "column": "crashes",
        "title": "Recorded injury crashes in Edinburgh, 2021 to 2025",
        "edges": [-1, 2, 5, 10, 20, 41],
        "names": ["fewer than 3", "3 to 5", "6 to 10", "11 to 20", "21 to 41"],
        "file": "hotspot_map_500m.png",
    },
    {
        "column": "fatal_or_serious",
        "title": "Fatal or serious crashes in Edinburgh, 2021 to 2025",
        "edges": [-1, 2, 4, 6, 9, 17],
        "names": ["fewer than 3", "3 to 4", "5 to 6", "7 to 9", "10 to 17"],
        "file": "serious_map_500m.png",
    },
]


def draw_map(squares, column, title, edges, names):
    """Return a map with one colour for each group of squares."""
    group = pd.cut(squares[column], edges, labels=names)
    colours = group.astype(str).map(dict(zip(names, COLOURS, strict=True)))

    fig, ax = plt.subplots(figsize=(10, 7.5))
    squares.plot(ax=ax, color=colours, edgecolor="white", linewidth=0.5)
    ax.set_axis_off()
    ax.set_title(title, loc="left")

    boxes = [Patch(color=c, label=n) for c, n in zip(COLOURS, names, strict=True)]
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


def top_squares(squares, column, road_share=0.10):
    """Return the highest squares that together hold 10% of road length."""
    ranked = squares.sort_values([column, "square_id"], ascending=[False, True])
    share = ranked["road_m"].cumsum() / ranked["road_m"].sum()
    return set(ranked.loc[share <= road_share, "square_id"])


if __name__ == "__main__":
    squares = gpd.read_file(SQUARES_PATH)
    for item in MAPS:
        fig, group = draw_map(
            squares, item["column"], item["title"], item["edges"], item["names"]
        )
        fig.savefig(FIGURES_FOLDER / item["file"], dpi=200, bbox_inches="tight")
        print("Saved:", item["file"])
        print(group.value_counts(sort=False).to_string())
        print()

    all_top = top_squares(squares, "crashes")
    serious_top = top_squares(squares, "fatal_or_serious")
    print("Top squares for all crashes:", len(all_top))
    print("Top squares for fatal or serious:", len(serious_top))
    print("In both lists:", len(all_top & serious_top))
