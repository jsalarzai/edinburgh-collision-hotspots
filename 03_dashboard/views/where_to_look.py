"""First page: a map and two lists of the places to look at first."""

from pathlib import Path

import pandas as pd
import pydeck as pdk
import streamlit as st
from pyproj import Transformer

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
TABLES_FOLDER = PROJECT_FOLDER / "05_results" / "tables"

# From very few crashes (grey) to the most crashes (dark blue)
COLOURS = {
    "fewer than 3": "#d0d0d0",
    "3 to 5": "#6aabf1",
    "6 to 10": "#257de0",
    "11 to 20": "#1757ac",
    "21 to 41": "#0b2f63",
}
EDGES = [2, 5, 10, 20, 41]
ORANGE = "#e07a1f"  # The border of the places on the list

# Two ways to choose the places. Each one has its own list and its own number
METHODS = {
    "Simple average": {
        "list": "look_first",
        "number": "past_average",
        "percent": 36,
        "about": (
            "**We recommend this list.** It ranks the squares by their average "
            "crashes per year. In our tests, it found 34% of the crashes in 2025 "
            "and 29% in January to June 2026."
        ),
    },
    "Machine learning": {
        "list": "model_first",
        "number": "model_number",
        "percent": 34,
        "about": (
            "**Use this list to compare.** A model learned from past years which "
            "squares may have the most crashes. In our tests, it found 34% of the "
            "crashes in 2025 and 26% in January to June 2026, so it was not better "
            "than the simple average. It also predicted too few crashes in the "
            "busiest places and in the more deprived areas."
        ),
    },
}
REASONS = {
    "crashes_here": "Past crashes here",
    "crashes_nearby": "Past crashes in the squares around it",
    "roads_and_junctions": "Roads and junctions",
    "traffic": "Traffic on main roads",
}

# Change metres (British National Grid) to longitude and latitude
TO_DEGREES = Transformer.from_crs("EPSG:27700", "EPSG:4326", always_xy=True)


def find_corners(square_id, size=500):
    """Return the corners of a square in degrees, because the map needs them."""
    x, y = map(int, square_id.split("_"))
    corners = [(x, y), (x + size, y), (x + size, y + size), (x, y + size)]
    return [list(TO_DEGREES.transform(*corner)) for corner in corners]


@st.cache_data
def load_squares():
    """Load both tables, and add the shape and the colour of each square."""
    squares = pd.read_csv(TABLES_FOLDER / "dashboard_squares.csv")
    model = pd.read_csv(TABLES_FOLDER / "dashboard_model.csv")
    squares = squares.merge(model, on="square_id", validate="one_to_one")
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
    """Return a map of all the squares, with a border around the chosen ones."""
    all_squares = pdk.Layer(
        "PolygonLayer",
        squares[["square_id", "corners", "colour", "streets", "crashes"]],
        id="squares",
        get_polygon="corners",
        get_fill_color="colour",
        get_line_color=[255, 255, 255],
        line_width_min_pixels=1,
        pickable=True,
    )
    borders = pdk.Layer(
        "PolygonLayer",
        squares.loc[squares["chosen"], ["corners"]],
        id="borders",
        get_polygon="corners",
        filled=False,
        get_line_color=[*bytes.fromhex(ORANGE[1:])],
        line_width_min_pixels=2,
        pickable=False,
    )
    return pdk.Deck(
        layers=[all_squares, borders],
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
    items = [("&#9632;", colour, name) for name, colour in COLOURS.items()]
    items.append(("&#9633;", ORANGE, "on this list"))
    # "nowrap" keeps each box and its words on the same line
    boxes = [
        f'<span style="white-space:nowrap"><span style="color:{colour}; '
        f'font-size:1.6em">{box}</span> {name}</span>'
        for box, colour, name in items
    ]
    st.markdown(" &nbsp; ".join(boxes), unsafe_allow_html=True)


def traffic_text(vehicles):
    """Write the traffic as text, and say when it is not known."""
    return "not known" if pd.isna(vehicles) else f"{vehicles:,.0f}"


def lists_text(place):
    """Say which of the two lists have this place."""
    if place["look_first"] and place["model_first"]:
        return "**On both lists** of places to look at first."
    if place["look_first"]:
        return "**Only on the simple average list** of places to look at first."
    if place["model_first"]:
        return "**Only on the machine learning list** of places to look at first."
    return "**Not on a list** of places to look at first."


def show_reasons(place):
    """Show how each reason changes the model's number for one place."""
    st.write("**Why the model gives this place its number**")
    if pd.isna(place["model_number"]):
        st.write("Not shown, because this place has fewer than 3 recorded crashes.")
        return
    effects = [f"× {place[name]:.1f}" for name in REASONS]
    st.dataframe({"Reason": REASONS.values(), "Effect": effects}, hide_index=True)
    st.caption(
        "× 2.0 doubles the model's number, compared with a typical square, and "
        "× 1.0 means no change. This explains the model, not why crashes happen."
    )
    st.caption(
        f"The model's number for 2026 is {place['model_number']:.1f}. In our tests it "
        "was too low for the busiest places, so use the likely range above."
    )


def show_details(place, method):
    """Show everything we know about one place, and one reason to be careful."""
    st.subheader(place["streets"])
    st.write(lists_text(place))

    left, right = st.columns(2)
    left.metric("Crashes in 5 years", place["crashes"])
    right.metric("Fatal or serious", place["fatal_or_serious"])
    left.metric("Likely crashes in 2026", place["likely_next_year"])
    right.metric("Main road vehicles per day", traffic_text(place["vehicles_per_day"]))

    if place["crashes"] == "fewer than 3":
        st.info("Few recorded crashes does not mean that this place is safe.")
    elif pd.isna(place["vehicles_per_day"]):
        st.info("We do not know the traffic here. This place may just be busy.")
    else:
        st.info("Compare the crashes with the traffic. Busy roads often have more.")

    if method == "Machine learning":
        show_reasons(place)


def show_list(squares, number):
    """Show the chosen places, with the highest number at the top."""
    first = squares[squares["chosen"]].sort_values(number, ascending=False)
    both = first["look_first"] & first["model_first"]
    st.dataframe(
        {
            "Place": first["streets"],
            "Crashes in 5 years": first["crashes"],
            "Fatal or serious": first["fatal_or_serious"],
            "Likely crashes in 2026": first["likely_next_year"],
            "Main road vehicles per day": first["vehicles_per_day"].map(traffic_text),
            "On both lists": both.map({True: "yes", False: "no"}),
        },
        hide_index=True,
    )


squares = load_squares()

st.title("Where should we look first?")
method = st.radio("How should we choose the places?", list(METHODS), horizontal=True)
choice = METHODS[method]
squares["chosen"] = squares[choice["list"]]
st.write(choice["about"])
st.write(
    "Each square is 500 m wide. Darker squares had more recorded crashes. "
    "Click on a square to see its details."
)

map_side, details_side = st.columns([3, 2], gap="large")
with map_side:
    st.write("**Recorded injury crashes, 2021 to 2025**")
    # The key keeps the clicked square when people change the method
    click = st.pydeck_chart(draw_map(squares), height=480, on_select="rerun", key="map")
    # Above the map, its small buttons would cover the legend
    show_legend()
with details_side:
    clicked = click.selection.objects.get("squares")
    if clicked:
        place = squares.set_index("square_id").loc[clicked[0]["square_id"]]
        show_details(place, method)
    else:
        st.info("Click on a square to see its details here.")

st.subheader(f"The {squares['chosen'].sum()} places to look at first")
st.write(
    f"These squares hold only 10% of the city's roads, but {choice['percent']}% of its "
    "recorded crashes. A person should check each place before making a decision."
)
show_list(squares, choice["number"])
