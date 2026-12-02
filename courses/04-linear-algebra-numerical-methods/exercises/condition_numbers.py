# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Condition numbers, a float gap, and a residual that hides the error."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


_full, reduced, _load, _u = la.classroom_chain(2)
print("cond1_two", la.condition_1(reduced))
print("cond2_two", la.condition_2_symmetric(reduced))
print("cond1_identity", la.condition_1(la.identity(2)))
ill, _rhs = la.ill_conditioned_pair()
print("cond1_ill", la.condition_1(ill))
if abs(la.condition_1(reduced) - 9.0) > 1e-9:
    raise SystemExit("The two-spring 1-norm condition number is not 9.")
if abs(la.condition_1(la.identity(2)) - 1.0) > 1e-12:
    raise SystemExit("The identity is not conditioned by 1.")
resid, forward = la.forward_error_example()
print("residual_norm", resid)
print("forward_error", forward)
print("float_gap", (0.1 + 0.2) - 0.3)
if abs(resid - 1.0 / 1024.0) > 1e-12 or abs(forward - 2.0 ** 0.5) > 1e-12:
    raise SystemExit("The residual and the solution error were mixed up.")
print("1e-12 and 1e-8 elsewhere in this course are programming gates, not code limits.")
