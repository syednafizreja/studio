# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("exact_m", s["udl_quarter_exact_down_m"])
print("one_m", s["udl_quarter_1_down_m"])
print("two_m", s["udl_quarter_2_down_m"])
print("four_m", s["udl_quarter_4_down_m"])
