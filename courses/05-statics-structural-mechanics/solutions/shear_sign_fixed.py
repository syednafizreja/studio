# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Restores positive shear as upward on the left face."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

left = st.shear_point_n(2.0, "left")
right = st.shear_point_n(2.0, "right")
jump = left - right
print("V_left_kN", left / 1000.0)
print("V_right_kN", right / 1000.0)
print("jump_kN", jump / 1000.0)
if abs(left / 1000.0 - 8.0) > 1e-9 or abs(right / 1000.0 + 4.0) > 1e-9:
    raise SystemExit("The shear diagram is 8 kN then -4 kN.")
if abs(jump - 12_000.0) > 1e-6:
    raise SystemExit("The jump must equal the point load.")
print("Positive shear upward on the left face makes the jump equal the downward load.")
