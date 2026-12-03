# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Compare elimination, NumPy, and SciPy on the dataset bar. Pages do not run this."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from academy_fem.elements.bar1d import stiffness
from academy_fem.solvers import residual_norm, solve_dense_numpy, solve_linear, solve_sparse

course = Path(__file__).resolve().parents[2]
data = json.loads((course / "data" / "bar.json").read_text(encoding="utf-8"))
length = data["length_m"] / data["elements"]
element = stiffness(data["modulus_pa"], data["area_m2"], length)
reduced = [[element[1][1]]]
load = [data["tip_force_n"]]
educational = solve_linear(reduced, load)
dense = solve_dense_numpy(reduced, load)
sparse = solve_sparse(reduced, load)
analytical = data["tip_force_n"] * length / (data["modulus_pa"] * data["area_m2"])
print(educational[0])
print(dense[0])
print(sparse[0])
print(analytical)
print(residual_norm(reduced, educational, load))
print("Agreement of three solvers is not a physical validation.")
