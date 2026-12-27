from pathlib import Path

import pandas as pd

DATA_DIR = Path("01_data/raw")
ID_COLS = ["collision_index", "collision_ref_no"]

for file_path in sorted(DATA_DIR.iterdir()):
    if file_path.suffix.lower() != ".csv":
        continue

    # Read every row: the files are not in random order, so the first rows
    # give misleading missing-value percentages.
    df = pd.read_csv(
        file_path,
        dtype={col: str for col in ID_COLS},
        na_values=["-1"],
        low_memory=False,
    )

    print(f"\n{'=' * 60}")
    print(f"{file_path.name}: {len(df):,} rows, {len(df.columns)} columns")

    summary = pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "missing_%": df.isna().mean().mul(100).round(1),
            "unique": df.nunique(),
            "example": df.apply(
                lambda s: s.dropna().iloc[0] if s.notna().any() else None
            ),
        }
    )
    print(summary.to_string())
