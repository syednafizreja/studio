# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""King-post truss. Tension is positive."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fem
snap = fem.snapshot()
print(snap["truss_rafter_n"])
print(snap["truss_chord_n"])
print("Pin-jointed members. No bending stiffness.")
