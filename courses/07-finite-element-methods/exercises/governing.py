# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Closed form of the fixed bar with a uniform axial load."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_fem.materials import BAR_L_M, BAR_Q_N_PER_M, E_PA, BAR_A_M2

ea = E_PA * BAR_A_M2
def field(x):
    return (BAR_Q_N_PER_M / ea) * (BAR_L_M * x - 0.5 * x * x)

print("u_mid_m", field(1.0))
print("u_tip_m", field(BAR_L_M))
print("N(L) is zero. u(0) is zero. This is the strong form, not a mesh.")
