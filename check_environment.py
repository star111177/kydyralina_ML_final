"""Check that your practice environment works (no internet needed).

Run it before you start practising:  python check_environment.py
It prints the library versions, loads the three data sets used in the exam
and compares their shapes with the expected ones. Exit code 0 = everything is fine.
"""
from __future__ import annotations

import sys
from importlib import import_module
from importlib.metadata import PackageNotFoundError, version

PINNED = {
    "numpy": "2.3.4",
    "scipy": "1.16.3",
    "pandas": "2.3.3",
    "matplotlib": "3.10.7",
    "scikit-learn": "1.7.2",
    "joblib": "1.5.2",
}

EXPECTED_SHAPES = {
    "load_diabetes": (442, 10),
    "load_breast_cancer": (569, 30),
    "load_wine": (178, 13),
}


def check_libraries() -> bool:
    """Print installed versions; return False if a library is missing."""
    ok = True
    for name, wanted in PINNED.items():
        try:
            found = version(name)
        except PackageNotFoundError:
            print(f"MISSING  {name} (pinned {wanted})")
            ok = False
            continue
        note = "" if found == wanted else f"  (differs from pinned {wanted}; results may differ slightly)"
        print(f"ok       {name} {found}{note}")
    return ok


def check_datasets() -> bool:
    """Load the three exam data sets and check their shapes."""
    datasets = import_module("sklearn.datasets")
    ok = True
    for loader, shape in EXPECTED_SHAPES.items():
        x, _ = getattr(datasets, loader)(return_X_y=True, as_frame=True)
        if x.shape == shape:
            print(f"ok       {loader}: X shape {x.shape}")
        else:
            print(f"FAIL     {loader}: X shape {x.shape}, expected {shape}")
            ok = False
    return ok


def main() -> int:
    print(f"Python {sys.version.split()[0]}")
    libs_ok = check_libraries()
    if not libs_ok:
        print("\nInstall the missing libraries: pip install -r requirements.txt")
        return 1
    data_ok = check_datasets()
    print("\nEnvironment OK." if data_ok else "\nEnvironment has problems, see FAIL lines above.")
    return 0 if data_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
