"""Rebuild all the processed data with one command."""

import subprocess
import sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent

# The order matters: the hourly table needs the weather,
# and the roads need the boundary
STEPS = [
    "build_data.py",
    "download_weather.py",
    "build_hours.py",
    "build_traffic.py",
    "download_boundary.py",
    "download_deprivation.py",
    "build_roads.py",
    "build_grid.py",
    "build_squares.py",
    "../features/build_features.py",
]

if __name__ == "__main__":
    for number, step in enumerate(STEPS, start=1):
        print(f"\n=== Step {number} of {len(STEPS)}: {step} ===", flush=True)
        subprocess.run([sys.executable, FOLDER / step], check=True)
    print("\nAll the data is ready.")
