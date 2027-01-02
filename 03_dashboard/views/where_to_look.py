"""First page: a map and two lists of the places to look at first."""

from pathlib import Path

import pandas as pd
import pydeck as pdk
import streamlit as st
from pydeck.bindings.json_tools import serialize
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
ORANGE = "#b4500b"  # The border of the places on the list

# Two ways to choose the places. Each one has its own list and its own number
METHODS = {
    "Simple average": {
        "list": "look_first",
        "number": "past_average",
        "test": (
            "**We recommend this list.** In our tests, it found 34% of the crashes in "
            "2025 and 29% in January to June 2026."
        ),
        "about": (
            "This list ranks the squares by their average crashes per year. The places "
            "on it hold only 10% of the city's roads, but 36% of its recorded crashes."
        ),
    },
    "Machine learning": {
        "list": "model_first",
        "number": "model_number",
        "test": (
            "**Use this list to compare.** In our tests, it found 34% of the crashes in "
            "2025 and 26% in January to June 2026."
        ),
        "about": (
            "A model learned from past years which squares may have the most crashes. "
            "The places on its list hold only 10% of the city's roads, but 34% of its "
            "recorded crashes. The model was not better than the simple average. It also "
            "predicted too few crashes in the busiest places and in the more deprived "
            "areas."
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


class SmallMap(pdk.Deck):
    """A map without empty spaces in its text, so it loads faster after each click."""

    def to_json(self):
        return serialize(self, compact=True)


def find_corners(square_id, size=500):
    """Return the corners of a square in degrees, because the map needs them."""
    x, y = map(int, square_id.split("_"))
    corners = [(x, y), (x + size, y), (x + size, y + size), (x, y + size)]
    # Five decimals are exact to about 1 m, and make the map smaller
    return [[round(n, 5) for n in TO_DEGREES.transform(*c)] for c in corners]


@st.cache_data
def load_squares():
    """Load both tables, and add a shape, a colour and its own name to each square."""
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

    # The search box needs a different name for each square, and shows this order
    squares = squares.sort_values("past_average", ascending=False, kind="stable")
    number = squares.groupby("streets").cumcount() + 1
    with_number = squares["streets"] + ", square " + number.astype(str)
    squares["streets"] = squares["streets"].where(number == 1, with_number)
    return squares.set_index("streets", drop=False)


def draw_map(squares, place_name):
    """Return a map of all the squares, with a border around the important ones."""
    # This layer has no id, so each new map forgets the last click.
    # If not, Streamlit would keep all the other squares pale
    all_squares = pdk.Layer(
        "PolygonLayer",
        squares[["corners", "colour", "streets", "crashes"]],
        get_polygon="corners",
        get_fill_color="colour",
        get_line_color=[255, 255, 255],
        line_width_min_pixels=1,
        pickable=True,
        # After a click, Streamlit slowly makes the other squares pale. In 5 seconds
        # this is so slow that the new map arrives before anybody can see it
        transitions={"getFillColor": 5000},
    )
    # The white line below the orange one makes it easy to see on every blue
    on_list = [
        pdk.Layer(
            "PolygonLayer",
            squares.loc[squares["chosen"], ["corners"]],
            get_polygon="corners",
            filled=False,
            get_line_color=[*bytes.fromhex(colour[1:])],
            line_width_min_pixels=width,
        )
        for colour, width in [("#ffffff", 5), (ORANGE, 3)]
    ]
    # A black border moves to the chosen place in 0.2 seconds, and the map stays still.
    # Before a choice, this border is around the whole city, and nobody can see it
    city = find_corners("308000_656000", size=28000)
    place = pdk.Layer(
        "PolygonLayer",
        [{"corners": squares.loc[place_name, "corners"] if place_name else city}],
        id="place",
        get_polygon="corners",
        filled=False,
        get_line_color=[0, 0, 0, 255 if place_name else 0],
        line_width_min_pixels=4,
        transitions={"getPolygon": 200, "getLineColor": 200},
    )
    return SmallMap(
        layers=[all_squares, *on_list, place],
        # Without a double click for zoom, the map reacts to one click at once
        views=[pdk.View("MapView", {"doubleClickZoom": False})],
        initial_view_state=pdk.ViewState(latitude=55.92, longitude=-3.225, zoom=10.1),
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
    st.write("Each square is 500 m wide.")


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
    reasons = dict(REASONS)
    if pd.isna(place["vehicles_per_day"]):
        reasons["traffic"] = "No main road with a traffic count"
    effects = [f"×{place[name]:.1f}" for name in reasons]
    table = {"Reason": reasons.values(), "Effect": effects}
    st.table(
        table,
        hide_index=True,
        hide_header=False,
        alt="Four reasons, and how each one changes the model's number",
    )
    st.write(
        "×2.0 doubles the model's number, compared with a typical square, and "
        "×1.0 means no change. This explains the model, not why crashes happen."
    )
    st.write(
        f"The model's number for 2026 is {place['model_number']:.1f}. In our tests it "
        "was too low for the busiest places, so use the likely range above."
    )


def show_details(place, method):
    """Show everything we know about one place, and one reason to be careful."""
    st.header(place["streets"])
    st.write(lists_text(place))

    # On a narrow screen, the numbers move below each other, so nothing is cut
    first_row, second_row = st.container(horizontal=True), st.container(horizontal=True)
    first_row.metric("Crashes in 5 years", place["crashes"], width=145)
    first_row.metric("Fatal or serious", place["fatal_or_serious"], width=145)
    second_row.metric("Likely crashes in 2026", place["likely_next_year"], width=145)
    second_row.metric(
        "Vehicles per day",
        traffic_text(place["vehicles_per_day"]),
        help="On motorways and A roads in 2025",
        width=145,
    )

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
    table = pd.DataFrame(
        {
            "Place": first["streets"],
            "Crashes in 5 years": first["crashes"],
            "Fatal or serious": first["fatal_or_serious"],
            "Vehicles per day": first["vehicles_per_day"].map(traffic_text),
            "Likely crashes in 2026": first["likely_next_year"],
            "On both lists": both.map({True: "yes", False: "no"}),
        }
    )
    with st.container(key="places"):
        # This table puts long names on two lines, so nobody has to swipe sideways
        st.table(
            table,
            height=450,
            hide_index=True,
            border="horizontal",
            alt="The places on this list, with their crashes and their traffic",
        )
    # A phone has space for four columns. The details of a place show the other two
    st.html(
        """
        <style>
        @media (max-width: 640px) {
            .st-key-places :is(th, td):nth-child(n + 5) {display: none;}
        }
        </style>
        """
    )


def choose_on_map():
    """Put the clicked square in the search box, so that both always agree."""
    for clicked in st.session_state.map.selection.objects.values():
        st.session_state.place = clicked[0]["streets"]


def protect_map_buttons():
    """Stop a click on "+" or "-" before it also chooses the square behind it."""
    st.html(
        """
        <script>
        document.addEventListener("pointerdown", (event) => {
            if (event.target.closest(".mapboxgl-ctrl")) event.stopPropagation();
        }, true);
        </script>
        """,
        unsafe_allow_javascript=True,
    )


squares = load_squares()

st.title("Where should we look first?")
method_side, search_side = st.columns([3, 2], gap="medium")
with method_side:
    method = st.radio(
        "How should we choose the places?", list(METHODS), horizontal=True
    )
with search_side:
    place_name = st.selectbox(
        "Find a place by street name",
        squares["streets"],
        index=None,
        placeholder="Type a street name",
        help="Each square has the names of one or two of its streets. "
        "If you cannot find your street, click on the map.",
        key="place",
    )

choice = METHODS[method]
squares["chosen"] = squares[choice["list"]]
st.write(choice["test"])

map_side, details_side = st.columns([3, 2], gap="medium")
# The details come first, because the map takes longer
with details_side:
    if place_name:
        show_details(squares.loc[place_name], method)
    else:
        st.info("Click on a square, or type a street name, to see its details here.")
with map_side:
    st.write("**Recorded injury crashes, 2021 to 2025.** Some are missing.")
    # The key keeps the same map, so only its colours and borders change
    st.pydeck_chart(
        draw_map(squares, place_name),
        height=450,
        on_select=choose_on_map,
        key="map",
        alt="Map of Edinburgh with 975 squares. About half of the places to look at "
        "first are in or near the city centre. The list below the map has them all.",
    )
    # Above the map, its small buttons would cover the legend
    show_legend()

st.header(f"The {squares['chosen'].sum()} places to look at first")
st.write(choice["about"], "A person should check each place before making a decision.")
show_list(squares, choice["number"])

# In Streamlit 1.69, a click on a map button also reaches the map
protect_map_buttons()
