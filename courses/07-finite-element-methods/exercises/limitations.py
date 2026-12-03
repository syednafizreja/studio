# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""An unrestrained bar is singular. No spring is added."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_fem.elements.bar1d import stiffness
from academy_fem.materials import BAR_A_M2, BAR_N_N, E_PA
from academy_fem.solvers import solve_linear

try:
    solve_linear(stiffness(E_PA, BAR_A_M2, 1.0), [0.0, BAR_N_N])
except ValueError as error:
    print(error)
else:
    raise SystemExit("The free bar was solved. The pivot check failed.")
