# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

beam = f.classroom_beam()
print("left_n", beam["left_n"])
print("right_n", beam["right_n"])
print("moment_n_m", beam["moment_n_m"])
print("down_m", beam["down_m"])
