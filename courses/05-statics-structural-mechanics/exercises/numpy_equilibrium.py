# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Solve the two equilibrium rows with NumPy after the hand solution."""

import numpy

matrix = numpy.array([[1.0, 1.0], [0.0, 6.0]])
load = numpy.array([12.0, 24.0])
left, right = numpy.linalg.solve(matrix, load)
print("R_A_kN", float(left))
print("R_B_kN", float(right))
if abs(float(left) - 8.0) > 1e-9 or abs(float(right) - 4.0) > 1e-9:
    raise SystemExit("NumPy did not return the hand reactions.")
print("The rows are vertical force and moment about the left pin, in kN and kN m. A solver does not add a physical hypothesis.")
