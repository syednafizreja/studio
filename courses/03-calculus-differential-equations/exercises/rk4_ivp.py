# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Classical fourth-order Runge-Kutta on the undamped oscillator."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

error = maths.undamped_period_error(maths.rk4_step, 200)
heun = maths.undamped_period_error(maths.heun_step, 200)
print("rk4 period error m", error)
print("heun period error m", heun)
if error > 1e-8:
    raise SystemExit("RK4 error is larger than the classroom bound of 1e-8 m")
print("Bound 1e-8 m is a programming check on a 0.02 m motion, not a structural tolerance.")
