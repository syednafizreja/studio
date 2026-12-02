# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Riemann, trapezoidal and Simpson sums against two exact integrals."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

def square(t):
    return t * t

print("integral t^2 on [0, 1] is 1/3")
print("simpson_2", maths.simpson(square, 0.0, 1.0, 2))
print("trapezoid_2", maths.trapezoid(square, 0.0, 1.0, 2))
print("mid_8", maths.riemann(square, 0.0, 1.0, 8, "mid"))
print("work exact J", maths.spring_work(maths.X0_M))
print("work mid 8", maths.riemann(lambda x: maths.STIFFNESS_N_PER_M * x, 0.0, maths.X0_M, 8, "mid"))
print("A sum is not exact just because the function returned a float.")
