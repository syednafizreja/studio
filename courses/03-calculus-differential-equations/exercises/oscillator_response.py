# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Analytical free response of the classroom damped oscillator."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

print("Pedagogical spring-mass oscillator. Not a building and not a research model.")
print("m kg", maths.MASS_KG)
print("k N/m", maths.STIFFNESS_N_PER_M)
print("c N s/m", maths.DAMPING_N_S_PER_M)
print("omega_n", maths.natural_frequency())
print("zeta", maths.damping_ratio())
print("omega_d", maths.damped_frequency())
x, v, a = maths.free_response(0.0)
print("x0", x, "v0", v, "a0", a)
print("resonance amplitude m", maths.steady_amplitude(maths.FORCE_N, maths.natural_frequency()))
print("magnification", maths.magnification(maths.FORCE_N, maths.natural_frequency()))
print("equation: m x'' + c x' + k x = F(t). Each term is a force, in newtons.")
