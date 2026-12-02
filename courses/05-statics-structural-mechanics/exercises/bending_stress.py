# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Bending stress on the teaching rectangle. Compression at the top is positive in the printout magnitude."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

moment = st.moment_point_n_m(2.0)
top = st.bending_stress_pa(moment, st.DEPTH_M / 2.0)
bottom = st.bending_stress_pa(moment, -st.DEPTH_M / 2.0)
print("M_kNm", moment / 1000.0)
print("I_m4", st.second_moment_m4())
print("top_MPa_compression", -top / 1e6)
print("bottom_MPa_tension", bottom / 1e6)
if abs(-top / 1e6 - 48.0) > 1e-6:
    raise SystemExit("The top fibre is at 48 MPa compression.")
if abs(st.bending_stress_pa(moment, 0.0)) > 1e-9:
    raise SystemExit("Bending stress on the centroidal axis is zero.")
print("sigma = -M y / I with y upward and M sagging positive. 48 MPa is not an allowable stress.")
