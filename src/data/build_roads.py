"""Download OS Open Roads and save the roads inside Edinburgh."""

from pathlib import Path
from urllib.request import urlretrieve

import geopandas as gpd

URL = (
    "https://api.os.uk/downloads/v1/products/OpenRoads/downloads"
    "?area=GB&format=ESRI%C2%AE+Shapefile&redirect"
)
DATA_FOLDER = Path(__file__).resolve().parents[2] / "01_data"
ZIP_PATH = DATA_FOLDER / "external" / "os_open_roads_gb.zip"
BOUNDARY_PATH = DATA_FOLDER / "external" / "edinburgh_boundary.gpkg"
OUTPUT_PATH = DATA_FOLDER / "processed" / "edinburgh_roads.gpkg"

# Old name: new name
COLUMNS = {
    "identifier": "road_id",
    "name1": "road_name",
    "roadNumber": "road_number",
    "function": "road_function",
    "formOfWay": "road_form",
    "geometry": "geometry",
}


def download_roads():
    """Download the Great Britain road file, unless we already have it."""
    if ZIP_PATH.exists():
        return
    print("Downloading 586 MB. This can take several minutes.")
    part_path = ZIP_PATH.with_suffix(".part")
    urlretrieve(URL, part_path)
    part_path.rename(ZIP_PATH)


def build_roads():
    """Return the Edinburgh roads, cut at the council boundary."""
    boundary = gpd.read_file(BOUNDARY_PATH)
    # NT is the 100 km map square that contains Edinburgh
    roads = gpd.read_file(
        f"zip://{ZIP_PATH}!data/NT_RoadLink.shp", bbox=tuple(boundary.total_bounds)
    )
    roads = gpd.clip(roads, boundary)
    roads = roads[list(COLUMNS)].rename(columns=COLUMNS)
    roads["length_m"] = roads.length.round(1)
    return roads.sort_values("road_id")


if __name__ == "__main__":
    download_roads()
    roads = build_roads()
    roads.to_file(OUTPUT_PATH)

    print("Saved:", OUTPUT_PATH.name)
    print("Road pieces:", len(roads))
    print("Different road IDs:", roads["road_id"].nunique())
    print("Total length in km:", round(roads["length_m"].sum() / 1000))
    print()
    lengths = roads.groupby("road_function")["length_m"].sum() / 1000
    print(lengths.sort_values(ascending=False).round(1))
