"""First page: a map and a list of the places to look at first."""

from pathlib import Path

import pandas as pd
import pydeck as pdk
import streamlit as st
from pyproj import Transformer

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
TABLE_PATH = PROJECT_FOLDER / "05_results" / "tables" / "dashboard_squares.csv"

# From very few crashes (grey) to the most crashes (dark blue)
COLOURS = {
    "fewer than 3": "#d0d0d0",
    "3 to 5": "#6aabf1",
    "6 to 10": "#257de0",
    "11 to 20": "#1757ac",
    "21 to 41": "#0b2f63",
}
EDGES = [2, 5, 10, 20, 41]

# Change metres (British National Grid) to longitude and latitude
TO_DEGREES = Transformer.from_crs("EPSG:27700", "EPSG:4326", always_xy=True)


def find_corners(square_id, size=500):
    """Return the corners of a square in degrees, because the map needs them."""
    x, y = map(int, square_id.split("_"))
    corners = [(x, y), (x + size, y), (x + size, y + size), (x, y + size)]
    return [list(TO_DEGREES.transform(*corner)) for corner in corners]


@st.cache_data
def load_squares():
    """Load the table, and add the shape and the colour of each square."""
    squares = pd.read_csv(TABLE_PATH)
    squares["corners"] = squares["square_id"].map(find_corners)

    small, *others = COLOURS
    count = pd.to_numeric(squares["crashes"], errors="coerce")
    group = pd.cut(count, EDGES, labels=others).astype(object).fillna(small)
    squares["colour"] = [list(bytes.fromhex(COLOURS[g][1:])) for g in group]
    return squares


def draw_map(squares):
    """Return a map with one coloured shape for each square."""
    layer = pdk.Layer(
        "PolygonLayer",
        squares[["square_id", "corners", "colour", "streets", "crashes"]],
        id="squares",
        get_polygon="corners",
        get_fill_color="colour",
        get_line_color=[255, 255, 255],
        line_width_min_pixels=1,
        opacity=0.6,
        pickable=True,
    )
    return pdk.Deck(
        layers=[layer],
        initial_view_state=pdk.ViewState(latitude=55.92, longitude=-3.25, zoom=10.2),
        map_style="light",
        tooltip={
            "text": "{streets}\nCrashes in 5 years: {crashes}",
            "style": {"color": "white"},
        },
    )


def show_legend():
    """Explain the colours of the map."""
    boxes = [
        f'<span style="color:{colour}; font-size:1.6em">&#9632;</span> {name}'
        for name, colour in COLOURS.items()
    ]
    text = "Recorded injury crashes, 2021 to 2025: " + " &nbsp; ".join(boxes)
    st.markdown(text, unsafe_allow_html=True)


def show_list(squares):
    """Show the places to look at first, with the most crashes at the top."""
    first = squares[squares["look_first"]]
    first = first.sort_values("past_average", ascending=False)
    traffic = first["vehicles_per_day"].map("{:,.0f}".format)
    traffic = traffic.where(first["vehicles_per_day"].notna(), "not known")
    st.dataframe(
        {
            "Place": first["streets"],
            "Crashes in 5 years": first["crashes"],
            "Fatal or serious": first["fatal_or_serious"],
            "Likely crashes in 2026": first["likely_next_year"],
            "Main road vehicles per day": traffic,
        },
        hide_index=True,
    )


squares = load_squares()

st.title("Where should we look first?")
st.write(
    "Each square is 500 m wide. Darker squares had more recorded crashes. "
    "Move the mouse over a square to see its streets."
)
show_legend()
st.pydeck_chart(draw_map(squares), height=480)

st.subheader(f"The {squares['look_first'].sum()} places to look at first")
st.write(
    "These squares hold only 10% of the city's roads, but 36% of its recorded "
    "crashes. A person should check each place before making a decision."
)
show_list(squares)