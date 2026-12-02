# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Beam reactions, a dot product, and two shears that do not commute."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


left, right = la.beam_reactions()
print("R1_kN", left)
print("R2_kN", right)
if abs(left - 8.0) > 1e-12 or abs(right - 4.0) > 1e-12:
    raise SystemExit("The beam reactions do not match the moment balance.")
product = la.dot([1.0, 2.0, 3.0], [1.0, 2.0, 2.0])
print("dot", product)
if product != 11.0:
    raise SystemExit("The dot product is not 11.")
ab, ba = la.noncommuting_pair()
print("AB_00", ab[0][0])
print("BA_00", ba[0][0])
if ab[0][0] != 2.0 or ba[0][0] != 1.0:
    raise SystemExit("The shear products are not 2 and 1.")
local = la.spring_local(100.0)
force = la.matvec(local, [0.0, 0.1])
print("one_spring_force", force)
print("A product of matrices is a sum of products. The printout is not a test of a beam in a laboratory.")
