# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Closed forms beside the discrete model."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("bar_closed_m", snap["bar_extension_m"])
print("bar_discrete_m", snap["bar_u2_m"])
print("beam_down_m", snap["beam_down_m"])
print("truss_rafter_n", snap["truss_rafter_n"])
print("patch_sigma_x_pa", snap["patch_sigma_x_pa"])
print("cst_tip_8_down_m", snap["cst_tip_8_down_m"])
print("The closed form is the comparator. A contour is not that comparator.")
