# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Jacobi, Gauss-Seidel, and conjugate gradient on one restrained chain."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


_full, reduced, load, _u = la.classroom_chain(2)
_x, jac_steps, jac_error = la.jacobi(reduced, load)
_x, gs_steps, gs_error = la.gauss_seidel(reduced, load)
_x, cg_steps, cg_error = la.conjugate_gradient(reduced, load)
print("jacobi_steps", jac_steps, "residual", jac_error)
print("gauss_seidel_steps", gs_steps, "residual", gs_error)
print("cg_steps", cg_steps, "residual", cg_error)
if (jac_steps, gs_steps, cg_steps) != (60, 31, 2):
    raise SystemExit("The step counts are not 60, 31, and 2.")
if max(jac_error, gs_error, cg_error) > 1e-8:
    raise SystemExit("A solver stopped above the residual gate.")
try:
    la.conjugate_gradient([[0.0, 1.0], [0.0, 0.0]], [1.0, 1.0])
except ValueError as error:
    print("nonsymmetric_refusal", error)
else:
    raise SystemExit("Conjugate gradient accepted a nonsymmetric matrix.")
print("The gate 1e-8 is a programming stop. It is not a structural tolerance.")
