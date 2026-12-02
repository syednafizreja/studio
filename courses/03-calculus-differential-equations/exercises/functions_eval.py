# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Evaluate the classroom functions. Run this before any numerical method.

The formulas are derived in lessons 00 and 03. This file only evaluates them.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import maths

print("Pedagogical functions. Not a measured test.")
print("s(2) m", maths.motion(2.0))
print("v(2) m/s", maths.motion_velocity(2.0))
print("a m/s2", maths.motion_acceleration())
print("F(0.02) N", maths.STIFFNESS_N_PER_M * 0.02)
print("domain note: the linear spring is claimed only for |x| <= 0.05 m")
