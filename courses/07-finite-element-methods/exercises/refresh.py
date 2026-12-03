# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("condition", s["condition"])
print("lambda_low_n_per_m", s["lambda_low_n_per_m"])
print("lambda_high_n_per_m", s["lambda_high_n_per_m"])
print("These eigenvalues belong to K. They are not frequencies.")
