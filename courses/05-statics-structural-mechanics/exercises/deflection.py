# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Downward displacement. v positive down, M sagging positive, EI v'' = -M."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

at_load = st.deflection_down_m(2.0) * 1000.0
at_four = st.deflection_down_m(4.0) * 1000.0
print("v_at_load_mm", at_load)
print("v_at_4m_mm", at_four)
if abs(st.deflection_down_m(0.0)) > 1e-12 or abs(st.deflection_down_m(6.0)) > 1e-12:
    raise SystemExit("The simple supports do not move.")
if abs(at_load - 6.4) > 1e-9:
    raise SystemExit("The displacement under the load is 6.4 mm downward.")
print("E is 200 GPa and I is 1/30000 m^4. Small slope, plane sections, constant EI.")
