# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Small SciPy checks beside closed forms. This is not a finite-element analysis."""

import sys
from pathlib import Path

import numpy as np
from scipy import linalg, optimize
from scipy.integrate import quad
from scipy.interpolate import interp1d

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

tie = b.worked_tie()
target_m = 0.0005


def residual(force_n: float) -> float:
    return b.elongation_m(force_n, tie["length_m"], tie["area_m2"], tie["young_pa"]) - target_m


root = optimize.brentq(residual, 0.0, 80_000.0, xtol=1e-10)
closed = b.force_for_elongation_n(target_m, tie["length_m"], tie["area_m2"], tie["young_pa"])
if abs(root - closed) > 1e-6:
    raise SystemExit("brentq and the closed form disagree")

chain = b.two_spring_chain(b.SPRING_K1_N_PER_M, b.SPRING_K2_N_PER_M, b.SPRING_F1_N, b.SPRING_F2_N)
stiffness = np.array([[chain["k11"], chain["k12"]], [chain["k12"], chain["k22"]]], dtype=float)
solved = linalg.solve(stiffness, np.array([b.SPRING_F1_N, b.SPRING_F2_N], dtype=float))
if abs(solved[0] - chain["u1_m"]) > 1e-12 or abs(solved[1] - chain["u2_m"]) > 1e-12:
    raise SystemExit("the linear solve and the equilibrium result disagree")

work, estimate = quad(lambda x: b.SPRING_K1_N_PER_M * x, 0.0, chain["u1_m"])
hand_work = b.spring_work_j(b.SPRING_K1_N_PER_M, chain["u1_m"])
if abs(work - hand_work) > 1e-8:
    raise SystemExit("the integral and k u^2 / 2 disagree")

governed = b.governing_area_m2(tie["force_n"], tie["length_m"], tie["young_pa"], 250.0e6, target_m)


def penalty(area_m2: float) -> float:
    # area + W * shortfall^2 is smallest a distance 1/(2W) on the
    # infeasible side of the bound. W keeps that gap inside the check below.
    shortfall = max(0.0, governed["area_m2"] - area_m2)
    return area_m2 + 1.0e12 * shortfall * shortfall


found = optimize.minimize_scalar(penalty, bounds=(1.0e-6, 1.0e-2), method="bounded", options={"xatol": 1.0e-12})
if abs(found.x - governed["area_m2"]) > 1e-8:
    raise SystemExit("the one-variable search missed the known area limit")

curve = interp1d(b.TIE_TABLE_FORCE_KN, b.TIE_TABLE_ELONGATION_MM, kind="linear", bounds_error=True)
at_25 = float(curve(25.0))
hand = b.linear_interpolate(b.TIE_TABLE_FORCE_KN, b.TIE_TABLE_ELONGATION_MM, 25.0)
if abs(at_25 - hand) > 1e-12:
    raise SystemExit("interpolation disagreed with the piecewise formula")

print("root_kN", b.format_number(root / 1000.0, 3))
print("closed_kN", b.format_number(closed / 1000.0, 3))
print("u1_mm", b.format_number(solved[0] * 1000.0, 3))
print("u2_mm", b.format_number(solved[1] * 1000.0, 3))
print("work_J", b.format_number(work, 3))
print("quad_error_estimate", estimate)
print("area_mm2", b.format_number(found.x * 1.0e6, 1))
print("governed_by", governed["governed_by"])
print("table_25_mm", b.format_number(at_25, 3))
