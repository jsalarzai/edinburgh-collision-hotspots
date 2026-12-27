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
    # The last number is how solid the colour is, so grey hides less of the map
    squares["colour"] = [
        [*bytes.fromhex(COLOURS[g][1:]), 90 if g == small else 160] for g in group
    ]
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
        pickable=True,
    )
    return pdk.Deck(
        layers=[layer],
        # Scrolling the page must not zoom the map. The + and - buttons still work
        views=[pdk.View("MapView", controller={"scrollZoom": False})],
        initial_view_state=pdk.ViewState(latitude=55.92, longitude=-3.25, zoom=10.1),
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


def traffic_text(vehicles):
    """Write the traffic as text, and say when it is not known."""
    return "not known" if pd.isna(vehicles) else f"{vehicles:,.0f}"


def show_details(place):
    """Show everything we know about one place, and one reason to be careful."""
    st.subheader(place["streets"])
    if place["look_first"]:
        st.write("**On the list** of places to look at first.")
    else:
        st.write("**Not on the list** of places to look at first.")

    left, right = st.columns(2)
    left.metric("Recorded crashes, 2021 to 2025", place["crashes"])
    right.metric("Fatal or serious", place["fatal_or_serious"])
    left.metric("Likely crashes in 2026", place["likely_next_year"])
    right.metric("Main road vehicles per day", traffic_text(place["vehicles_per_day"]))

    if place["crashes"] == "fewer than 3":
        st.info("Few recorded crashes does not mean that this place is safe.")
    elif pd.isna(place["vehicles_per_day"]):
        st.info("We do not know the traffic here. This place may just be busy.")
    else:
        st.info("Compare the crashes with the traffic. Busy roads often have more.")


def show_list(squares):
    """Show the places to look at first, with the most crashes at the top."""
    first = squares[squares["look_first"]]
    first = first.sort_values("past_average", ascending=False)
    st.dataframe(
        {
            "Place": first["streets"],
            "Crashes in 5 years": first["crashes"],
            "Fatal or serious": first["fatal_or_serious"],
            "Likely crashes in 2026": first["likely_next_year"],
            "Main road vehicles per day": first["vehicles_per_day"].map(traffic_text),
        },
        hide_index=True,
    )


squares = load_squares()

st.title("Where should we look first?")
st.write(
    "Each square is 500 m wide. Darker squares had more recorded crashes. "
    "Click on a square to see its details."
)
show_legend()

map_side, details_side = st.columns([3, 2], gap="large")
with map_side:
    click = st.pydeck_chart(draw_map(squares), height=480, on_select="rerun")
with details_side:
    chosen = click.selection.objects.get("squares")
    if chosen:
        show_details(squares.set_index("square_id").loc[chosen[0]["square_id"]])
    else:
        st.info("Click on a square to see its details here.")

st.subheader(f"The {squares['look_first'].sum()} places to look at first")
st.write(
    "These squares hold only 10% of the city's roads, but 36% of its recorded "
    "crashes. A person should check each place before making a decision."
)
show_list(squares)
