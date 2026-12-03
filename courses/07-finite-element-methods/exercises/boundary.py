# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("u2_m", s["bar_u2_m"])
print("reaction_n", s["bar_reaction_n"])
print("The reaction is the force on the bar.")
