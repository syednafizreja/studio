# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Newton on x^2 - 2 and on the cubic spring residual."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

roots = maths.newton(maths.square_residual, maths.square_slope, 1.0, 6)
print("sqrt2 history")
for value in roots:
    print(value, maths.square_residual(value))
cubic = maths.newton(maths.cubic_residual, maths.cubic_slope, 0.05, 8)
print("cubic root", cubic[-1], "residual", maths.cubic_residual(cubic[-1]))
print("The linear guess 0.05 m is not the root. The cubic term is still several newtons there.")
print("cover optimum m-equivalent", maths.cover_optimum(), "cost", maths.cover_cost(maths.cover_optimum()))
