# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Both sides of the weak form on the exact end-loaded bar."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_fem.materials import BAR_L_M, BAR_N_N, E_PA, BAR_A_M2

slope = BAR_N_N / (E_PA * BAR_A_M2)
# Any v with v(0) = 0. Use v(x) = x / L, so v(L) = 1 and the integral of dv/dx is 1.
left = E_PA * BAR_A_M2 * slope * 1.0
right = BAR_N_N * 1.0
print("internal_virtual_work_n_m", left * BAR_L_M / BAR_L_M)
print("external_virtual_work_n_m", right)
print("gap", left - right)
print("The identity uses a test function that vanishes at the fixed end.")
