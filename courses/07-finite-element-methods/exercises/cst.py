# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Patch stress of the plane-stress triangle."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("sigma_x_pa", snap["patch_sigma_x_pa"])
print("sigma_y_pa", snap["patch_sigma_y_pa"])
print("The element is a constant-strain triangle. It is not a shell and not a brick.")
