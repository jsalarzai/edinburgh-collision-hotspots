"""Second page: the hours, days and months with the most crashes."""

from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

PROJECT_FOLDER = Path(__file__).resolve().parents[2]
TABLE_PATH = PROJECT_FOLDER / "05_results" / "tables" / "dashboard_times.csv"

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
MONTHS += ["Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
# Each time has two lines, so that the names fit on a phone
TIMES = {
    0: "12 to\n3 am",
    3: "3 to\n6 am",
    6: "6 to\n9 am",
    9: "9 am\nto 12",
    12: "12 to\n3 pm",
    15: "3 to\n6 pm",
    18: "6 to\n9 pm",
    21: "9 pm\nto 12",
}
# From few crashes (light blue) to the most crashes (dark blue)
BLUES = ["#dbeafb", "#6aabf1", "#1757ac", "#0b2f63"]


def clock(hour):
    """Write an hour like people say it, such as 4 pm."""
    return f"{hour % 12 or 12} {'am' if hour < 12 else 'pm'}"


def draw_bars(table, busy):
    """Return a bar chart, with the busiest bars in dark blue."""
    table = table.assign(busy=table["time"].isin(busy))
    return (
        alt.Chart(table)
        .mark_bar(cornerRadiusEnd=4)
        .encode(
            x=alt.X("name", sort=None, title=None, axis=alt.Axis(labelAngle=0)),
            y=alt.Y("crashes", title="Crashes in 5 years"),
            color=alt.condition("datum.busy", alt.value(BLUES[3]), alt.value(BLUES[1])),
            tooltip=[alt.Tooltip("name", title="Time"), "crashes"],
        )
        .properties(height=280)
    )


def draw_week(table):
    """Return a table of coloured boxes, one for each day and time."""
    label = table["crashes"].map("{:.0f}".format).where(table["crashes"].notna(), "<3")
    table = table.assign(label=label, darkness=table["crashes"].fillna(0))
    base = alt.Chart(table).encode(
        x=alt.X(
            "name",
            sort=None,
            title=None,
            axis=alt.Axis(
                labelAngle=0,
                labelOverlap=False,
                labelFlush=False,
                labelExpr="split(datum.label, '\\n')",
            ),
        ),
        y=alt.Y("day", sort=DAYS, title=None),
        tooltip=[
            "day",
            alt.Tooltip("name", title="Time"),
            alt.Tooltip("label", title="Crashes"),
        ],
    )
    boxes = base.mark_rect(stroke="white", strokeWidth=2).encode(
        color=alt.Color("darkness", scale=alt.Scale(range=BLUES), legend=None)
    )
    numbers = base.mark_text(fontSize=14).encode(
        text="label",
        color=alt.condition(
            "datum.darkness > 60", alt.value("white"), alt.value("black")
        ),
    )
    return (boxes + numbers).properties(height=320)


times = pd.read_csv(TABLE_PATH)
hours = times[times["view"] == "hour"]
week = times[times["view"] == "day and time"].sort_values("time")
months = times[times["view"] == "month"]

st.title("When do crashes happen?")
st.write("**Recorded injury crashes in Edinburgh, 2021 to 2025.** Some are missing.")

st.header("The busiest time is 4 pm to 7 pm")
st.write(
    "About 27% of crashes happen in these three hours. "
    "If you visit a place, try to see it at this time too."
)
st.altair_chart(
    draw_bars(hours.assign(name=hours["time"].map(clock)), [16, 17, 18]),
    alt="Bar chart with the crashes in each hour. There are very few at night, a small "
    "peak at 8 am, and the most from 4 pm to 7 pm.",
)

st.header("Friday is different in the early afternoon")
st.write(
    "From 12 pm to 3 pm, Friday had 104 crashes. Monday to Thursday had 59 to 67. "
    'We write "<3" when the number is fewer than 3.'
)
st.altair_chart(
    draw_week(week.assign(name=week["time"].map(TIMES))),
    alt="Table with the crashes for each day and time. From Monday to Friday, 3 to 6 pm "
    "has the most crashes. On Friday, 12 to 3 pm is almost as busy.",
)

st.header("August had the most crashes, and January had the fewest")
st.write("We do not know why. Other years could be different.")
name = months["time"].map(lambda month: MONTHS[month - 1])
st.altair_chart(
    draw_bars(months.assign(name=name), [8]),
    alt="Bar chart with the crashes in each month. August has the most, with 246. "
    "January has the fewest, with 169.",
)

st.info(
    "These are counts, not risk. More people travel in the late afternoon, "
    "so more crashes do not mean that each journey is more dangerous."
)
