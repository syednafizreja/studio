# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""The characteristic roots 3 and 1, and a power iteration."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


matrix = [[2.0, 1.0], [1.0, 2.0]]
large, small = la.symmetric_eigenvalues(matrix)
print("large", large)
print("small", small)
if abs(large - 3.0) > 1e-12 or abs(small - 1.0) > 1e-12:
    raise SystemExit("The eigenvalues are not 3 and 1.")
for value in (large, small):
    vector = la.eigenvector_symmetric(matrix, value)
    image = la.matvec(matrix, vector)
    gap = la.norm2([image[i] - value * vector[i] for i in range(2)])
    print("eigenpair_residual", gap)
    if gap > 1e-12:
        raise SystemExit("A v is not lambda v.")
rayleigh, _vector = la.power_iteration(matrix, [1.0, 0.0], 12)
print("rayleigh", rayleigh)
if abs(rayleigh - 3.0) > 1e-8:
    raise SystemExit("Twelve power steps did not approach 3.")
print("A sign flip of an eigenvector is still that eigenvector. These roots are not buckling loads.")
