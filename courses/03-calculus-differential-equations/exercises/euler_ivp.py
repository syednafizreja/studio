# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Forward Euler on x' = -2x and on the undamped oscillator.

The scalar equation has the solution x0 exp(-2t). Euler is compared with
that solution. Agreement is not assumed from the fact that a loop finished.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

exact = maths.scalar_exact(0.5)
coarse = maths.scalar_euler(maths.X0_M, 2.0, 0.1, 5)
fine = maths.scalar_euler(maths.X0_M, 2.0, 0.05, 10)
print("exact", exact)
print("euler_h_0.1", coarse, "error", abs(coarse - exact))
print("euler_h_0.05", fine, "error", abs(fine - exact))
print("oscillator euler period error", maths.undamped_period_error(maths.euler_step, 200))
print("euler energy ratio over 50 steps", maths.euler_energy_ratio(50))
if maths.euler_energy_ratio(50) <= 1.0:
    raise SystemExit("forward Euler should have added energy on this oscillator")
