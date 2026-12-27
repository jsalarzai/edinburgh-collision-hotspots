"""Third page: what the numbers mean, and what they cannot tell us."""

import streamlit as st

st.title("How to read this")

# Short lines are easier to read, so this page does not use the full width
with st.container(width=800):
    st.subheader("What the numbers mean")
    st.markdown(
        """
| You see | It means |
|---|---|
| **Crash** | A crash on a public road where someone was hurt, and the police know about it |
| **Recorded crashes** | All crashes in the square in five years, 2021 to 2025 |
| **Fatal or serious** | Crashes where someone died or was badly hurt |
| **Likely crashes in 2026** | The normal range for one year. The real number can still be outside it |
| **Fewer than 3** | 0, 1 or 2 crashes. We do not show the exact number, to protect people |
| **Main road vehicles per day** | Traffic on motorways and A roads in 2025. "Not known" means that we have no number |
"""
    )

    st.subheader("An example")
    st.write(
        "The square with Princes Street and South Bridge had 41 crashes in five "
        "years. That is about 8 each year. For 2026 we say 3 to 12, because the "
        "number goes up and down by chance."
    )

    st.subheader("How we choose the places")
    st.write(
        "We rank the squares by their average crashes per year. Then we take the "
        "highest ones until they hold 10% of the city's roads. We also tried "
        "machine learning, but it was not better than this simple method."
    )

    st.subheader("How good is it?")
    st.markdown(
        """
- We tested the method on 2025. The places it chose held **34 of every 100 crashes**.
  The other 66 happened somewhere else.
- **Main roads alone did better.** Motorways and A roads are also 10% of the city's
  roads, and they had **42 of every 100 crashes** in 2025. So if a square has a main
  road, start there. 
- We tested the likely range on 2023, 2024 and 2025. The real number was inside it
  for **98 of every 100 squares**, and for about 95 of every 100 of the busiest ones.
- The list finds few crashes in the most deprived areas (16 of every 100), and also in
  the least deprived areas (17 of every 100). **It must not be the only list you use.**
"""
    )

    st.subheader("What it cannot tell you")
    st.markdown(
        """
- **Which place is the most dangerous.** Busy places have more crashes.
- **That a place is safe.** Some crashes are never reported to the police.
- **Why crashes happen.** Someone must visit the place to find out.
- **What changed recently.** A new road layout is not in the old numbers.
"""
    )

    st.subheader("Do not use it to")
    st.markdown(
        """
- decide where police patrol
- say that a place is safe
- judge the people who live in an area
"""
    )
