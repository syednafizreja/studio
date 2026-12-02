# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Trapezoid, Simpson, and Gauss-Legendre against two exact integrals."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


def square(t):
    return t * t

def fourth(t):
    return t ** 4

trap = la.trapezoid(square, 0.0, 1.0, 2)
simp = la.simpson(square, 0.0, 1.0, 2)
gl2 = la.gauss_legendre(fourth, 0.0, 1.0, 2)
gl3 = la.gauss_legendre(fourth, 0.0, 1.0, 3)
print("trap_x2", trap)
print("simpson_x2", simp)
print("gl2_x4", gl2)
print("gl3_x4", gl3)
if abs(trap - 0.375) > 1e-12 or abs(simp - 1.0 / 3.0) > 1e-12:
    raise SystemExit("The t^2 rules do not match 0.375 and 1/3.")
if abs(gl3 - 0.2) > 1e-12 or abs(gl2 - 0.2) < 1e-4:
    raise SystemExit("Three-point Gauss should hit 0.2 and two-point Gauss should miss it.")
print("The spring chain did not use these rules. Its stiffness was given as a number.")
