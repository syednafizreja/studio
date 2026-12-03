# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Plane-stress patch. Not a shell."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import fem
snap = fem.snapshot()
print(snap["patch_sigma_x_pa"])
print(snap["patch_sigma_y_pa"])
print("Constant-strain triangle. Not a shell and not a brick.")
