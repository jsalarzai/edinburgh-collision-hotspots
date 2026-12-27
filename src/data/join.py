"""Join vehicles and casualties to collisions, keeping one row per crash."""

import pandas as pd
from decode import CASUALTY_CODES, COLLISION_CODES, VEHICLE_CODES, decode
from load_data import load_edinburgh


def count_per_crash(table, column, prefix):
    """Count each group in one column, with one row per crash."""
    counts = pd.crosstab(table["collision_index"], table[column])
    counts.columns = [
        f"{prefix}_{name.lower().replace(' ', '_')}" for name in counts.columns
    ]
    return counts.reset_index()


def build_crash_table():
    """Return one row per Edinburgh crash, with vehicle and casualty counts."""
    collisions, vehicles, casualties = load_edinburgh()
    collisions = decode(collisions, COLLISION_CODES)
    vehicles = decode(vehicles, VEHICLE_CODES)
    casualties = decode(casualties, CASUALTY_CODES)

    hurt = count_per_crash(casualties, "casualty_type", "hurt")
    involved = count_per_crash(vehicles, "vehicle_type", "vehicles")

    crashes = collisions
    for counts in [hurt, involved]:
        crashes = crashes.merge(
            counts, on="collision_index", how="left", validate="one_to_one"
        )
        # No match means none were counted, so use 0 instead of missing
        new_columns = counts.columns.drop("collision_index")
        crashes[new_columns] = crashes[new_columns].fillna(0).astype(int)
    return crashes


if __name__ == "__main__":
    crashes = build_crash_table()

    print("Rows:", len(crashes))
    print("Different crash IDs:", crashes["collision_index"].nunique())
    print()
    print(crashes.filter(like="hurt_").sum())
    print()
    print(crashes.filter(like="vehicles_").sum())
