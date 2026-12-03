# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 07 exercise. Teaching bar and beam only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem as f

strain = f.bar_strain()
energy = f.E_PA * f.BAR_A_M2 * strain * strain * f.BAR_L_M
work = f.BAR_N_N * f.bar_extension_m()
print("internal_n_m", energy)
print("external_n_m", work)
print("The two sides are the weak form on the real displacement.")
