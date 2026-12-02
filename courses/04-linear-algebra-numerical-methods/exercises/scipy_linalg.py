# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""SciPy compared with the hand solve. Run this file without python -I.

A matching residual is not a matching permutation. SciPy may order pivots
differently. Do not test an exact P from another version.
"""

import sys
from pathlib import Path

import numpy as np
from scipy import linalg as sla

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


def main():
    _full, reduced, load, displacements = la.classroom_chain(2)
    matrix = np.array(reduced, dtype=float)
    rhs = np.array(load, dtype=float)
    solved = sla.solve(matrix, rhs)
    missing = np.linalg.norm(matrix @ solved - rhs)
    print("scipy_u_m", solved)
    print("scipy_residual", missing)
    if missing > 1e-10:
        raise SystemExit("SciPy did not solve the two-spring system.")
    if np.max(np.abs(solved - np.array(displacements[1:]))) > 1e-10:
        raise SystemExit("SciPy and the hand elimination disagree.")
    values = sla.eigvalsh(matrix)
    classroom = sorted(la.symmetric_eigenvalues(reduced))
    print("eigvalsh", values)
    if np.max(np.abs(values - np.array(classroom))) > 1e-8:
        raise SystemExit("The symmetric eigenvalues disagree.")
    design, observations = la.line_fit_data()
    fit, _residual, _rank, _singular = np.linalg.lstsq(
        np.array(design, dtype=float), np.array(observations, dtype=float), rcond=None
    )
    hand = la.least_squares_normal(design, observations)
    print("lstsq", fit)
    if np.max(np.abs(fit - np.array(hand))) > 1e-10:
        raise SystemExit("The least-squares fits disagree.")
    print("Agreement of two solvers is not a measurement of a spring.")


if __name__ == "__main__":
    main()
