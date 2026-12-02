# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Shear and sagging moment on the 6 m classroom beam."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

print("V_left_kN", st.shear_point_n(1.0) / 1000.0)
print("V_right_kN", st.shear_point_n(3.0) / 1000.0)
print("M_peak_kNm", st.moment_point_n_m(2.0) / 1000.0)
print("M_4m_kNm", st.moment_point_n_m(4.0) / 1000.0)
jump = st.shear_point_n(2.0, "left") - st.shear_point_n(2.0, "right")
print("shear_jump_N", jump)
if abs(jump - 12_000.0) > 1e-6:
    raise SystemExit("The shear jump must equal the downward point load.")
if abs(st.moment_point_n_m(2.0) / 1000.0 - 16.0) > 1e-9:
    raise SystemExit("The peak moment is 16 kN m under the load.")
print("Positive shear is upward on the left face. Positive moment compresses the top.")
