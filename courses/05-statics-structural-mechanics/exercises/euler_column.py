# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Ideal Euler load for a 20 mm pin-ended column, 2 m long."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

pinned = st.euler_load_n() / 1000.0
free = st.euler_load_n(effective_factor=2.0) / 1000.0
print(pinned, free, st.slenderness_ratio())
if abs(st.slenderness_ratio() - 400.0) > 1e-9:
    raise SystemExit("slenderness moved")
if abs(free * 4.0 - pinned) > 1e-9:
    raise SystemExit("fixed-free should be one quarter of pin-pin")
print("Ideal Euler load. Straight, concentric, elastic. Not a design load.")
