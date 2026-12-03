# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""One-point and two-point errors on the integral of xi squared."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("one_point_error", snap["quadratic_one_point_error"])
print("two_point_error", snap["quadratic_two_point_error"])
print("bar_gap_n_per_m", snap["gauss_bar_gap_n_per_m"])
print("One point integrates a constant. It misses xi squared.")
