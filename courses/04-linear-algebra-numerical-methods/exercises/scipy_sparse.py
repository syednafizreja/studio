# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""SciPy CSR storage of the three-spring reduced matrix. Run without python -I."""

import sys
from pathlib import Path

import numpy as np
from scipy import sparse

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


def main():
    _full, reduced, load, displacements = la.classroom_chain(3)
    matrix = sparse.csr_matrix(np.array(reduced, dtype=float))
    product = matrix @ np.array(displacements[1:], dtype=float)
    gap = np.linalg.norm(product - np.array(load, dtype=float))
    print("scipy_nnz", matrix.nnz)
    print("matvec_gap", gap)
    if matrix.nnz != 7 or gap > 1e-10:
        raise SystemExit("SciPy's CSR matrix does not match the reduced chain.")
    print("CSR here stores one teaching matrix. It is not a finite-element assembly.")


if __name__ == "__main__":
    main()
