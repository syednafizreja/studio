# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Prismatic bar: stress, strain, and extension."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

bar = st.axial_bar()
print("stress_MPa", bar["stress_pa"] / 1e6)
print("strain", bar["strain"])
print("extension_mm", bar["extension_m"] * 1000.0)
if abs(bar["stress_pa"] / 1e6 - 80.0) > 1e-9:
    raise SystemExit("The axial stress is 80 MPa.")
if abs(bar["extension_m"] * 1000.0 - 0.8) > 1e-9:
    raise SystemExit("The extension is 0.8 mm.")
print("The formula is N L / (A E). It assumes a centric force, constant A and E, and small strain.")
