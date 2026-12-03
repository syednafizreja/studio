# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Element stiffness of a 1 m bar, and the one-element tip."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_fem.elements.bar1d import stiffness
from academy_fem.materials import BAR_A_M2, BAR_L_M, BAR_N_N, E_PA

ke = stiffness(E_PA, BAR_A_M2, 1.0)
print("ke11_n_per_m", ke[0][0])
print("tip_m", BAR_N_N * BAR_L_M / (E_PA * BAR_A_M2))
print("The tip is P L / (E A). The stiffness is EA/L.")
