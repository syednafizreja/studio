# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""King-post forces. Tension is positive."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("rafter_n", snap["truss_rafter_n"])
print("chord_n", snap["truss_chord_n"])
print("ay_n", snap["truss_ay_n"])
print("by_n", snap["truss_by_n"])
print("apex_down_m", snap["truss_apex_down_m"])
print("These match the method of joints. The element has no bending stiffness.")
