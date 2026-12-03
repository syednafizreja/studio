# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Linear weights, their sum, and the quadratic sum at one station."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_fem.shape_functions import bar_shape, quadratic_shape

linear = bar_shape(0.5, 2.0)
quadratic = quadratic_shape(0.5, 2.0)
print("N1", linear[0])
print("N2", linear[1])
print("sum", sum(linear))
print("quadratic_sum", sum(quadratic))
print("The sum is 1. A quadratic sum is not a quadratic element.")
