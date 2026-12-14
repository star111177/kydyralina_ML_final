"""Print the library versions and load the three exam data files.

Run it from the exam folder: python check_environment.py
"""
from __future__ import annotations

import importlib
import sys
from pathlib import Path

LIBRARIES = ["numpy", "pandas", "matplotlib", "sklearn"]
FILES = {"auto_mpg.csv": (398, 9), "wine_quality_red.csv": (1599, 12), "seeds.csv": (210, 8)}


def main() -> None:
    print("Python", sys.version.split()[0])
    problems: list[str] = []
    for name in LIBRARIES:
        try:
            print(name, importlib.import_module(name).__version__)
        except ImportError as error:
            problems.append(f"{name}: {error}")
    if not problems:
        import pandas as pd

        for name, shape in FILES.items():
            path = Path(__file__).resolve().parent / "data" / name
            if not path.exists():
                problems.append(f"missing file: {path}")
                continue
            found = pd.read_csv(path).shape
            print(name, found)
            if found != shape:
                problems.append(f"{name}: expected {shape}, found {found}")
    if problems:
        print("\n".join(problems))
        raise SystemExit("Environment NOT OK. Call the instructor.")
    print("Environment OK.")


if __name__ == "__main__":
    main()
