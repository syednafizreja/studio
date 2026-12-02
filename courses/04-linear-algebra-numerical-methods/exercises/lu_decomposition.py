# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""LU factors of the two-spring matrix, then a second solve with the same factors."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


_full, reduced, load, displacements = la.classroom_chain(2)
lower, upper, pivots, _swaps = la.lu_factor(reduced)
print("U22", upper[1][1])
if abs(upper[1][1] - 50.0) > 1e-12:
    raise SystemExit("The (2, 2) entry of U is not 50.")
rebuilt = la.matmul(la.permutation_matrix(pivots), reduced)
factors = la.matmul(lower, upper)
gap = max(abs(rebuilt[i][j] - factors[i][j]) for i in range(2) for j in range(2))
print("reconstruction_gap", gap)
if gap > 1e-12:
    raise SystemExit("P A and L U disagree.")
again = la.lu_solve(reduced, [0.0, 20.0])
print("double_load_m", again)
if abs(again[0] - 0.2) > 1e-12 or abs(again[1] - 0.4) > 1e-12:
    raise SystemExit("Doubling the load did not double the displacement.")
print("The same factors serve a second load. SciPy may store the permutation differently.")
