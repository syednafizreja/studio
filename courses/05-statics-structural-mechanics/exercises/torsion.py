# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Circular shaft: tau = T r / J and theta = T L / (G J)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

shear_mpa = st.torsion_shear_pa() / 1e6
twist = st.twist_rad()
print(shear_mpa, twist)
if abs(shear_mpa - 15.915494309189533) > 1e-9:
    raise SystemExit("surface shear moved")
if abs(twist - 0.010345071300973199) > 1e-12:
    raise SystemExit("twist moved")
print("Saint-Venant circular shaft. Not a rectangle. Not a design stress.")
