# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("u1_m", s["bar_u1_m"])
print("patch_rigid_n", s["patch_rigid_n"])
print("member_length_m", s["member_length_m"])
print("The inclined member is not loaded.")
