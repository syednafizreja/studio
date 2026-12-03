# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

gap = g.parabola_interpolation_gap()
print("sampled_m", gap["sampled_m"])
print("true_m", gap["true_m"])
print("gap_m", gap["gap_m"])
print("SciPy interpolated the samples. It did not replace the parabola.")
