# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("nodes", int(s["bar_nodes"]))
print("extension_m", s["bar_extension_m"])
print("stress_pa", s["bar_stress_pa"])
print("A node count is not a stress.")
