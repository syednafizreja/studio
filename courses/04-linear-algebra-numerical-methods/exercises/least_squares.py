# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Normal equations for three points that do not lie on one line."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


design, observations = la.line_fit_data()
fit = la.least_squares_normal(design, observations)
print("intercept", fit[0])
print("slope", fit[1])
if abs(fit[0] - 7.0 / 6.0) > 1e-12 or abs(fit[1] - 0.5) > 1e-12:
    raise SystemExit("The fit is not intercept 7/6 and slope 1/2.")
predicted = la.matvec(design, fit)
resid = [observations[i] - predicted[i] for i in range(3)]
column = [row[1] for row in design]
ones = [row[0] for row in design]
print("residual_dot_ones", la.dot(resid, ones))
print("residual_dot_t", la.dot(resid, column))
if abs(la.dot(resid, ones)) > 1e-12 or abs(la.dot(resid, column)) > 1e-12:
    raise SystemExit("The residual is not orthogonal to the columns.")
print("Two solvers agreeing would still not mean these three points were measured.")
