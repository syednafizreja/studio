# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Starter for the course project.

The file checks that you can import the course tools and it prints the model.
The calculation, the figure, the tests, and the saved files are the work.
"""

import importlib
import sys
from pathlib import Path

NEEDED = ("numpy", "scipy", "matplotlib", "pandas", "pytest")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
import barbench as b

print("Pedagogical prismatic-bar study. Not a research model.")
missing = []
for name in NEEDED:
    try:
        importlib.import_module(name)
    except ImportError:
        missing.append(name)
        print(name, "missing")
    else:
        print(name, "imports")

tie = b.STEEL_TIE
print("Worked tie", tie["name"], tie["length_m"], "m", tie["force_kN"], "kN")
print("Classroom table", b.DATA_BARS.name)
print("Next: validate rows, loop the load cases, use NumPy, pandas, a figure, and a SciPy root.")
print("Do not replace a missing force with zero.")
if missing:
    print("Install courses/02-python-engineering/requirements.txt before the full study.")
