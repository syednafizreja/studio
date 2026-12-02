# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Compare analytical and numerical displacement at one undamped period."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

n = 200
euler = maths.undamped_period_error(maths.euler_step, n)
heun = maths.undamped_period_error(maths.heun_step, n)
rk4 = maths.undamped_period_error(maths.rk4_step, n)
print("steps", n)
print("euler_m", euler)
print("heun_m", heun)
print("rk4_m", rk4)
if not (rk4 < heun < euler):
    raise SystemExit("expected rk4 error < heun error < euler error")
print("The ordering is the check. A method that merely returns a list has not passed.")
