"""Download the City of Edinburgh council boundary and save it as a file."""

from pathlib import Path
from urllib.parse import urlencode

import geopandas as gpd

OUTPUT_PATH = (
    Path(__file__).resolve().parents[2]
    / "01_data"
    / "external"
    / "edinburgh_boundary.gpkg"
)

URL = (
    "https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/"
    "Local_Authority_Districts_DEC_2025_Boundaries_UK_BFC/FeatureServer/0/query"
)
SETTINGS = {
    "where": "LAD25CD='S12000036'",
    "outFields": "LAD25CD,LAD25NM",
    "outSR": 4326,
    "f": "geojson",
}


def download_boundary():
    """Return the council boundary, measured in metres (British National Grid)."""
    boundary = gpd.read_file(f"{URL}?{urlencode(SETTINGS)}")
    return boundary.to_crs("EPSG:27700")


if __name__ == "__main__":
    boundary = download_boundary()
    boundary.to_file(OUTPUT_PATH)

    print("Saved:", OUTPUT_PATH.name)
    print("Area name:", boundary["LAD25NM"].iloc[0])
    print("Shapes:", len(boundary))
    print("Size in square km:", round(boundary.area.sum() / 1_000_000, 1))
