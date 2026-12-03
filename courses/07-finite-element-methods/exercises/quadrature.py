# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("bar_gap", s["gauss_bar_gap_n_per_m"])
print("quadratic_one", s["quadratic_one_point_error"])
print("quadratic_two", s["quadratic_two_point_error"])
