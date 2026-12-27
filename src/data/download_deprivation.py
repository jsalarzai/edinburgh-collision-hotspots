"""Download the deprivation rank of every postcode in Edinburgh (SIMD 2020)."""

from pathlib import Path
from urllib.parse import urlencode

import pandas as pd

OUTPUT_PATH = (
    Path(__file__).resolve().parents[2]
    / "01_data"
    / "external"
    / "edinburgh_deprivation.csv"
)

URL = (
    "https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services/"
    "Online_ONS_Postcode_Directory_Live/FeatureServer/0/query"
)
PAGE_SIZE = 2000
SETTINGS = {
    "where": "LAD26CD='S12000036'",
    "outFields": "PCDS,EAST1M,NORTH1M,LSOA11CD,IMD20IND",
    "returnGeometry": "false",
    "orderByFields": "PCDS",
    "resultRecordCount": PAGE_SIZE,
    "f": "json",
}
NAMES = {
    "PCDS": "postcode",
    "EAST1M": "easting",
    "NORTH1M": "northing",
    "LSOA11CD": "data_zone",
    "IMD20IND": "deprivation_rank",
}


def download_deprivation():
    """Return one row for each postcode, with its deprivation rank."""
    # The website gives 2,000 rows at a time, so ask again until a page is not full
    pages = []
    while not pages or len(pages[-1]) == PAGE_SIZE:
        settings = SETTINGS | {"resultOffset": PAGE_SIZE * len(pages)}
        answer = pd.read_json(f"{URL}?{urlencode(settings)}", typ="series")
        pages.append(pd.json_normalize(answer["features"]))

    postcodes = pd.concat(pages, ignore_index=True)
    postcodes.columns = postcodes.columns.str.removeprefix("attributes.")
    postcodes = postcodes.rename(columns=NAMES)
    numbers = ["easting", "northing", "deprivation_rank"]
    return postcodes.astype(dict.fromkeys(numbers, int))


if __name__ == "__main__":
    postcodes = download_deprivation()
    postcodes.to_csv(OUTPUT_PATH, index=False)

    print("Saved:", OUTPUT_PATH.name)
    print("Postcodes:", len(postcodes))
    print("Small areas:", postcodes["data_zone"].nunique())
    print("Lowest rank:", postcodes["deprivation_rank"].min())
    print("Highest rank:", postcodes["deprivation_rank"].max())
