# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Checklist and one recovered stress."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("checklist", ",".join(fem.checklist()))
print("bar_stress_pa", snap["bar_stress_pa"])
print("The displacement is solved. The stress is recovered. This is not CalculiX.")
