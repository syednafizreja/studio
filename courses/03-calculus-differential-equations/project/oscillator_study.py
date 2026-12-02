# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Integrated study of one pedagogical damped oscillator.

This is a classroom model: one mass, one spring, one damper, one axis.
It is not a simulation of a building and it is not a research result.
Change the mass, the stiffness, the damping, or the step count, and say
what the analytical solution does and what the numerical error does.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

MASS = maths.MASS_KG
STIFFNESS = maths.STIFFNESS_N_PER_M
DAMPING = maths.DAMPING_N_S_PER_M
X0 = maths.X0_M
V0 = maths.V0_M_S

print("1. System: one mass on a linear spring and a linear damper.")
print("2. m", MASS, "kg; k", STIFFNESS, "N/m; c", DAMPING, "N s/m")
print("3. Governing equation: m x'' + c x' + k x = 0 for free motion.")
print("   m x'' is mass times acceleration, in newtons.")
print("   c x' is the damper force, in newtons.")
print("   k x is the spring force, in newtons.")
print("4. Initial conditions: x(0) =", X0, "m; v(0) =", V0, "m/s")
wn = maths.natural_frequency(STIFFNESS, MASS)
zeta = maths.damping_ratio(DAMPING, STIFFNESS, MASS)
wd = maths.damped_frequency(DAMPING, STIFFNESS, MASS)
print("5. Analytical case: underdamped free vibration.")
print("   omega_n", wn, "rad/s; zeta", zeta, "; omega_d", wd, "rad/s")
x, v, a = maths.free_response(0.0, MASS, DAMPING, STIFFNESS, X0, V0)
print("   check x(0)", x, "v(0)", v, "a(0)", a)
print("6. Numerical method: classical RK4 on the first-order system x'=v, v'=(-c v - k x)/m")
print("7. Comparison at one undamped period, damping set to 0 so the exact return is known.")
for name, step in (("euler", maths.euler_step), ("heun", maths.heun_step), ("rk4", maths.rk4_step)):
    print("  ", name, maths.undamped_period_error(step, 200), "m")
print("8. Time step: RK4 error at 100 steps", maths.undamped_period_error(maths.rk4_step, 100))
print("   RK4 error at 200 steps", maths.undamped_period_error(maths.rk4_step, 200))
state = maths.free_response(0.2, MASS, DAMPING, STIFFNESS, X0, V0)
print("9. At t = 0.2 s the analytical damped state is")
print("   x", state[0], "m; v", state[1], "m/s; a", state[2], "m/s2")
print("10. Physical reading: the motion oscillates near omega_d and the amplitude falls as exp(-zeta omega_n t).")
print("11. Numerical error: Euler's energy ratio over 50 undamped steps is", maths.euler_energy_ratio(50))
print("    A ratio above 1 means the method added energy. The damper did not. The step did.")
print("12. Assumptions: linear spring, linear damper, one coordinate, constant coefficients, no other force.")
print("    Those assumptions fail for a building, a gap, a yield, or a recorded ground motion.")
print("dimensions", maths.force_dimensions_ok())
