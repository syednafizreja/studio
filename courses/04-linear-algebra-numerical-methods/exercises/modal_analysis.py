# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Two unit masses on the spring chain. Not a building."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


_full, reduced, _load, _u = la.classroom_chain(2)
values = la.symmetric_eigenvalues(reduced)
omegas = [value ** 0.5 for value in values]
print("omega_high_rad_s", omegas[0])
print("omega_low_rad_s", omegas[1])
low = la.eigenvector_symmetric(reduced, values[1])
ratio = low[1] / low[0]
print("lower_mode_ratio", ratio)
if abs(ratio - (1.0 + 5.0 ** 0.5) / 2.0) > 1e-9:
    raise SystemExit("The lower mode ratio is not the golden ratio.")
for value in values:
    vector = la.eigenvector_symmetric(reduced, value)
    image = la.matvec(reduced, vector)
    gap = la.norm2([image[i] - value * vector[i] for i in range(2)])
    if gap > 1e-9:
        raise SystemExit("K phi is not omega^2 M phi. M is the identity here.")
print("M is I, so omega^2 is an ordinary eigenvalue of K. The chain is not a diaphragm.")
