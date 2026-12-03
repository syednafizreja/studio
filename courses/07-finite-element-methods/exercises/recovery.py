# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

s = f.snapshot()
print("stress_pa", s["bar_stress_pa"])
print("doubled_extension_m", s["doubled_e_extension_m"])
print("beam_stress_pa", s["beam_stress_pa"])
