# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("length_m", s["member_length_m"])
print("cosine", s["member_cosine"])
print("rigid_n", s["truss_rigid_n"])
print("No load was applied to the Course 06 member.")
