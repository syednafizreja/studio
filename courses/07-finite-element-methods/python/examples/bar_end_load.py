# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""One-element bar checked against P L / (E A)."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fem
snap = fem.snapshot()
print(snap["bar_extension_m"])
print(snap["bar_stress_pa"])
print("Educational bar. Not a building.")
