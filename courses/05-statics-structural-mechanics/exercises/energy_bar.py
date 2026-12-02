# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Strain energy of the axial bar, and Castigliano's derivative."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

energy = st.bar_strain_energy_j()
extension_mm = st.axial_bar()["extension_m"] * 1000.0
apex_mm = st.truss_apex_down_m() * 1000.0
print(energy, extension_mm, apex_mm)
if abs(energy - 16.0) > 1e-9:
    raise SystemExit("strain energy moved")
if abs(extension_mm - 0.8) > 1e-9:
    raise SystemExit("Castigliano should recover 0.8 mm")
if abs(apex_mm - 0.57) > 1e-9:
    raise SystemExit("truss virtual work moved")
print("Linear elastic energy. A zero residual is not safety.")
