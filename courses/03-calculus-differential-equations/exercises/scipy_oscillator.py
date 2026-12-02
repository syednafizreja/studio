# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""SciPy's solve_ivp, only after the equation and a hand stepper exist.

solve_ivp does not replace the derivation. Its result is checked against
the analytical displacement. A smooth array is not evidence by itself.
"""

import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

mass = maths.MASS_KG
stiffness = maths.STIFFNESS_N_PER_M
period = 2.0 * np.pi / maths.natural_frequency(stiffness, mass)

def deriv(_t, y):
    x, v = y
    return (v, -(stiffness / mass) * x)

sol = solve_ivp(
    deriv,
    (0.0, float(period)),
    (maths.X0_M, maths.V0_M_S),
    t_eval=(float(period),),
    rtol=1e-8,
    atol=1e-10,
)
if not sol.success:
    raise SystemExit(sol.message)
numerical = float(sol.y[0, -1])
exact, _v, _a = maths.free_response(float(period), mass, 0.0, stiffness, maths.X0_M, maths.V0_M_S)
error = abs(numerical - exact)
print("scipy_x", numerical)
print("exact_x", exact)
print("error_m", error)
if error > 1e-7:
    raise SystemExit("solve_ivp disagrees with the analytical oscillator beyond 1e-7 m")
print("Tolerance 1e-7 m is the library check on this toy. It is not a structural tolerance.")
