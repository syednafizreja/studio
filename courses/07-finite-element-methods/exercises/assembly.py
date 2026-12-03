# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Two-element end-loaded bar after the support is imposed."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("u1_m", snap["bar_u1_m"])
print("u2_m", snap["bar_u2_m"])
print("reaction_n", snap["bar_reaction_n"])
print("The middle value is the exact line at 1 m. Assembly did the bookkeeping.")
