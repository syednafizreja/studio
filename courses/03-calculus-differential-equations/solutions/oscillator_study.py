# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Solution of the integrated oscillator study.

Read project/README.md and write your own defence before you treat this
file as yours. The numbers come from python/maths.py.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

print("Solution. Pedagogical oscillator. Not a building.")
print("omega_n", maths.natural_frequency())
print("zeta", maths.damping_ratio())
print("omega_d", maths.damped_frequency())
print("work of the initial spring force, J", maths.spring_work(maths.X0_M))
print("initial energy, J", maths.energy(maths.X0_M, maths.V0_M_S))
print("The initial energy equals the spring work because v(0) = 0.")
for n in (50, 100, 200, 400):
    print(
        "n",
        n,
        "euler",
        maths.undamped_period_error(maths.euler_step, n),
        "rk4",
        maths.undamped_period_error(maths.rk4_step, n),
    )
over = maths.characteristic(maths.MASS_KG, 80.0, maths.STIFFNESS_N_PER_M)
print("overdamped kind at c = 80", over["kind"], "r1", over["r1"], "r2", over["r2"])
x, v, _a = maths.free_response(0.5, damping=80.0)
print("overdamped x(0.5)", x, "v(0.5)", v)
print("Defence: omega_n depends on k and m only. Damping changes omega_d and the decay, not omega_n.")
print("Defence: resonance magnification at zeta = 0.1 is", maths.magnification(2.0, 10.0))
print("Defence: a smooth Euler plot can still be wrong because the energy ratio is", maths.euler_energy_ratio(40))
