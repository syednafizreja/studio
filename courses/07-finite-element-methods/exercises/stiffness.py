# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

k = f.bar_stiffness(f.E_PA, f.BAR_A_M2, 1.0)
print("k00", k[0][0])
print("force", f.matvec(k, [0.0, 0.0004]))
print("The element forces are equal and opposite.")
