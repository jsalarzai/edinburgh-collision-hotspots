"""Start the dashboard: uv run streamlit run 03_dashboard/app.py"""

import streamlit as st

st.set_page_config(page_title="Edinburgh crash hotspots", layout="wide")

page = st.navigation(
    [
        st.Page("views/where_to_look.py", title="Where to look first"),
        st.Page("views/when_crashes_happen.py", title="When crashes happen"),
        st.Page("views/how_to_read.py", title="How to read this"),
    ]
)

# The side menu stays in place when people change the page, so the warning does too
with st.sidebar:
    st.warning(
        "**Recorded crashes only. Some are missing.**\n\n"
        "A place with few recorded crashes is not always safe, and a place with "
        "many may just be busy.\n\n"
        "Do not use this dashboard to decide where police patrol."
    )
    # Small text in the normal colour is easier to read than a grey caption
    st.write(
        ":small[A learning project, not an official tool. Data: Department for "
        "Transport, Open Government Licence v3.0. Contains OS data © Crown copyright "
        "and database right 2026. Background map © OpenStreetMap contributors, © CARTO.]"
    )

page.run()
