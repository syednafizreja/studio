# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""QR and the three least-squares routes on one design matrix."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


design, observations = la.line_fit_data()
q, r = la.gram_schmidt(design)
print("R00", r[0][0])
if abs(r[0][0] - 3.0 ** 0.5) > 1e-12:
    raise SystemExit("The first diagonal of R is not sqrt(3).")
qtq = la.matmul(la.transpose(q), q)
gap = max(abs(qtq[i][j] - (1.0 if i == j else 0.0)) for i in range(2) for j in range(2))
print("orthogonality_gap", gap)
if gap > 1e-12:
    raise SystemExit("Q transpose Q is not the identity at roundoff.")
normal = la.least_squares_normal(design, observations)
by_qr = la.least_squares_qr(design, observations)
by_svd = la.least_squares_svd(design, observations)
spread = abs(normal[0] - by_qr[0]) + abs(normal[1] - by_qr[1])
spread += abs(normal[0] - by_svd[0]) + abs(normal[1] - by_svd[1])
print("route_gap", spread)
if spread > 1e-9:
    raise SystemExit("The three least-squares routes disagree by more than roundoff.")
_u, sigmas, _v = la.svd_thin([[1.0, 1.0], [2.0, 2.0]])
print("singular_values", sigmas)
if abs(sigmas[1]) > 1e-12:
    raise SystemExit("The rank-1 matrix did not produce a zero singular value.")
print("Classical Gram-Schmidt is the teaching method. A library routine may use Householder.")
