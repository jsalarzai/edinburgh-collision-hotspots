"""Load the three STATS19 files and keep only Edinburgh."""

from pathlib import Path

import pandas as pd

RAW_FOLDER = Path(__file__).resolve().parents[2] / "01_data" / "raw"
EDINBURGH_CODE = "S12000036"


def load_file(name):
    """Load one raw file: 'collision', 'vehicle' or 'casualty'."""
    path = RAW_FOLDER / f"dft-road-casualty-statistics-{name}-last-5-years.csv"
    return pd.read_csv(path, dtype={"collision_index": str}, low_memory=False)


def load_edinburgh():
    """Return the Edinburgh collisions, vehicles and casualties."""
    collisions = load_file("collision")
    vehicles = load_file("vehicle")
    casualties = load_file("casualty")

    in_edinburgh = collisions["local_authority_highway_current"] == EDINBURGH_CODE
    collisions = collisions[in_edinburgh].copy()

    # The other two files do not say where the collision was, so match by ID
    ids = collisions["collision_index"]
    vehicles = vehicles[vehicles["collision_index"].isin(ids)].copy()
    casualties = casualties[casualties["collision_index"].isin(ids)].copy()

    return collisions, vehicles, casualties


if __name__ == "__main__":
    collisions, vehicles, casualties = load_edinburgh()
    print(f"Collisions: {len(collisions):,}")
    print(f"Vehicles:   {len(vehicles):,}")
    print(f"Casualties: {len(casualties):,}")
