# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Hand-checkable spring chains solved by elimination."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


full, reduced, load, displacements = la.classroom_chain(2)
print("two_springs_m", displacements)
missing = la.norm2(la.residual(reduced, displacements[1:], load))
print("residual_N", missing)
if abs(displacements[1] - 0.1) > 1e-12 or abs(displacements[2] - 0.2) > 1e-12:
    raise SystemExit("The two-spring displacements are not 0.1 m and 0.2 m.")
if missing > 1e-12:
    raise SystemExit("The two-spring residual is not a numerical zero.")
_full3, _reduced3, _load3, three = la.classroom_chain(3)
print("three_tip_m", three[-1])
if abs(three[-1] - 0.3) > 1e-12:
    raise SystemExit("The three-spring tip is not 0.3 m.")
free = la.assemble_chain([100.0, 100.0])
print("free_chain", la.classify_system(free, [-10.0, 0.0, 10.0]))
print("unbalanced", la.classify_system(free, [0.0, 0.0, 10.0]))
print("A zero residual means these equations were solved. It does not mean the springs were measured.")
