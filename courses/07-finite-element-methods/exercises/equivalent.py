# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("one_moment_n_m", s["one_element_moment_n_m"])
print("one_down_m", s["one_element_down_m"])
print("two_moment_n_m", s["beam_moment_n_m"])
print("two_down_m", s["beam_down_m"])
