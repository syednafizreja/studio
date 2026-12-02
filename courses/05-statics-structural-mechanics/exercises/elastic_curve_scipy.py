# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Quadrature check of the elastic curve. SciPy is used only after the closed form."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

try:
    from scipy.integrate import cumulative_trapezoid
except ImportError as exc:
    raise SystemExit("scipy is required for this exercise") from exc

import numpy as np

x = np.linspace(0.0, st.BEAM_L_M, 4001)
moment = np.array([st.moment_point_n_m(float(station)) for station in x])
flexural = st.E_PA * st.second_moment_m4()
curvature = -moment / flexural
slope = cumulative_trapezoid(curvature, x, initial=0.0)
# v(0) = 0 is already in the integration. The pin at x = L fixes the constant slope.
end = float(np.trapezoid(slope, x))
slope = slope - end / st.BEAM_L_M
down_mm = cumulative_trapezoid(slope, x, initial=0.0) * 1000.0
target = st.deflection_down_m(2.0) * 1000.0
index = int(round(2.0 / st.BEAM_L_M * (len(x) - 1)))
print(float(down_mm[index]), target)
if abs(float(down_mm[index]) - target) > 0.02:
    raise SystemExit("quadrature does not recover the closed form")
print("Euler-Bernoulli quadrature. Shear deformation is not included.")
