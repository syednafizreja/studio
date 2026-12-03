# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("wrong_tip_m", s["wrong_tip_down_m"])
print("wrong_reaction_n", s["wrong_load_node_n"])
print("correct_down_m", s["beam_down_m"])
print("Refinement of the wrong support does not become the Course 05 beam.")
