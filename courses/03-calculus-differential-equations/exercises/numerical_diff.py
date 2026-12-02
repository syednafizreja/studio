# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Forward and central differences against the exact derivative of s(t)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

exact = maths.motion_velocity(1.0)
print("exact v(1)", exact)
for h in (0.1, 0.01, 0.001):
    forward = maths.forward_difference(maths.motion, 1.0, h)
    central = maths.central_difference(maths.motion, 1.0, h)
    print("h", h, "forward", forward, "forward_error", forward - exact, "central", central, "central_error", central - exact)
print("For s(t) = t^2 + 3t the forward error equals h. The central error is roundoff.")
