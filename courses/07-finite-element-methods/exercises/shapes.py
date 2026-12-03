# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

n1, n2 = f.bar_shape(0.0)
print("N1", n1)
print("N2", n2)
print("sum", n1 + n2)
print("jacobian_m", f.snapshot()["jacobian_m"])
