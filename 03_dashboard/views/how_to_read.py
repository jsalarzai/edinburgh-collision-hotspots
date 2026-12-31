"""Third page: what the numbers mean, and what they cannot tell us."""

import streamlit as st

st.title("How to read this")
st.write("**This dashboard has recorded crashes only.** Some are missing.")

# Short lines are easier to read, so this page does not use the full width
with st.container(width=800):
    st.header("What the numbers mean")
    st.markdown(
        """
| You see | It means |
|---|---|
| **Crash** | A crash on a public road where someone was hurt, and the police know about it |
| **Crashes in 5 years** | All recorded crashes in the square, from 2021 to 2025 |
| **Fatal or serious** | Crashes where someone died or was badly hurt |
| **Likely crashes in 2026** | The normal range for one year. The real number can still be outside it |
| **Fewer than 3** | 0, 1 or 2 crashes. We do not show the exact number, to protect people |
| **Vehicles per day** | Traffic on the main roads (motorways and A roads) in 2025. "Not known" means that we have no number |
| **Orange border** | The place is on the list that you chose |
| **Black border** | The place that you chose on the map or in the search box |
| **×2.0** | This reason doubles the model's number, compared with a typical square |
"""
    )

    st.header("An example")
    st.write(
        "The square with Princes Street and South Bridge had 41 crashes in five "
        "years. That is about 8 each year. For 2026 we say 3 to 12, because the "
        "number goes up and down by chance."
    )

    st.header("How we choose the places")
    st.markdown(
        """
There are two lists. Each one takes its highest squares until they hold 10% of the
city's roads.

- **Simple average** ranks the squares by their average crashes per year. We recommend
  this list, because everyone can check it.
- **Machine learning** is a model that learned from past years. It uses past crashes in
  the square and around it, the roads and junctions, and the traffic. We show it so that
  you can compare.

38 places are on both lists.
"""
    )

    st.header("How good is it?")
    st.markdown(
        """
We counted how many new crashes happened in the chosen 10% of the roads:

| Way of choosing | 2025 | January to June 2026 |
|---|---|---|
| Simple average | 34 of every 100 | 29 of every 100 |
| Machine learning | 34 of every 100 | 26 of every 100 |
| All motorways and A roads | 42 of every 100 | 40 of every 100 |

- **Machine learning was not better than the simple average.** It also predicted too few
  crashes in the busiest places and in the more deprived areas.
- **Main roads alone did better than both.** So if a square has a main road, start there.
- The numbers for 2026 are provisional, so they can still change.
- We tested the likely range on 2023, 2024 and 2025. The real number was inside it
  for **98 of every 100 squares**, and for about 95 of every 100 of the busiest ones.
- The simple average list finds few crashes in the most deprived areas (16 of every 100),
  and also in the least deprived areas (17 of every 100). **It must not be the only list
  you use.**
"""
    )

    st.header("What it cannot tell you")
    st.markdown(
        """
- **Which place is the most dangerous.** Busy places have more crashes.
- **That a place is safe.** Some crashes are never reported to the police.
- **Why crashes happen.** Someone must visit the place to find out.
- **What changed recently.** A new road layout is not in the old numbers.
"""
    )

    st.header("Do not use it to")
    st.markdown(
        """
- decide where police patrol
- say that a place is safe
- judge the people who live in an area
"""
    )
