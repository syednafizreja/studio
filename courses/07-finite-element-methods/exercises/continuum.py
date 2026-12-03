# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Plane-stress and plane-strain D11. Plane stress is the teaching default."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("plane_stress_d11_pa", snap["plane_stress_d11_pa"])
print("plane_strain_d11_pa", snap["plane_strain_d11_pa"])
print("Neither matrix is a shell bending stiffness.")
