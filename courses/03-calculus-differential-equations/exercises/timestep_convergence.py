# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Error against the analytical oscillator as the step count doubles."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

previous_rk = None
previous_euler = None
for n in (50, 100, 200, 400):
    euler = maths.undamped_period_error(maths.euler_step, n)
    rk4 = maths.undamped_period_error(maths.rk4_step, n)
    rk_ratio = None if previous_rk is None else previous_rk / rk4
    euler_ratio = None if previous_euler is None else previous_euler / euler
    print("n", n, "euler", euler, "rk4", rk4, "euler_ratio", euler_ratio, "rk4_ratio", rk_ratio)
    previous_rk = rk4
    previous_euler = euler
if maths.undamped_period_error(maths.rk4_step, 100) / maths.undamped_period_error(maths.rk4_step, 200) < 8.0:
    raise SystemExit("RK4 error did not fall like a convergent fourth-order method")
print("A factor near 16 is the fourth-order prediction. The gate used here is 8.")
