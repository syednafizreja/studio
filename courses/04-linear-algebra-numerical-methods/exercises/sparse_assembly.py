# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Coordinate storage of the three-spring reduced matrix."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


full, reduced, load, displacements = la.classroom_chain(3)
triples = la.coo_entries(reduced)
values, columns, pointers = la.csr_from_coo(triples, 3)
print("nnz", len(triples))
print("dense_entries", 9)
print("bandwidth", la.bandwidth(reduced))
print("row_pointers", pointers)
product = la.sparse_matvec(values, columns, pointers, displacements[1:])
dense = la.matvec(reduced, displacements[1:])
gap = la.norm2([product[i] - dense[i] for i in range(3)])
print("sparse_dense_gap", gap)
if len(triples) != 7 or la.bandwidth(reduced) != 1 or gap > 1e-12:
    raise SystemExit("Sparse storage does not describe the reduced matrix.")
local = la.spring_local(100.0)
print("local", local)
print("Seven nonzeros are this chain. They are not a finite-element mesh.")
