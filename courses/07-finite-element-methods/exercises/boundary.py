# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Free displacements and the reaction of the classroom bar."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("u_free_m", snap["bar_u1_m"], snap["bar_u2_m"])
print("reaction_n", snap["bar_reaction_n"])
print("The reaction is K u minus F on the fixed row. It is not a second applied load.")
