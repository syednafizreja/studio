# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Cantilever handbook check and the two-element classroom beam."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("cantilever_down_m", snap["cantilever_down_m"])
print("cantilever_rotation_rad", snap["cantilever_rotation_rad"])
print("beam_down_m", snap["beam_down_m"])
print("beam_moment_n_m", snap["beam_moment_n_m"])
print("Shear deformation is not in these numbers. This is not a Timoshenko element.")
