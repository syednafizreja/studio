# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Print the analytical checks beside the discrete answers. This is not the exercise file."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_fem.materials import BAR_A_M2, BAR_L_M, BAR_N_N, E_PA
from academy_fem.verification import (
    cantilever,
    exact_cantilever_down_m,
    exact_cantilever_rotation_rad,
    snapshot,
)

course = Path(__file__).resolve().parents[1]
bar = json.loads((course / "data" / "bar.json").read_text(encoding="utf-8"))
tip = BAR_N_N * BAR_L_M / (E_PA * BAR_A_M2)
print("dataset tip", bar["tip_force_n"] * bar["length_m"] / (bar["modulus_pa"] * bar["area_m2"]))
print("closed tip", tip)
values = snapshot()
print("discrete tip", values["bar_extension_m"])
print("reaction", values["bar_reaction_n"])
print("stress", values["bar_stress_pa"])
print("truss rafter", values["truss_rafter_n"])
beam = cantilever()
print("cantilever down", beam["down_m"], exact_cantilever_down_m())
print("cantilever rotation", beam["rotation_rad"], exact_cantilever_rotation_rad())
print("cantilever moment", beam["reaction_moment_n_m"])
print("patch", values["patch_sigma_x_pa"])
print("cst tips", values["cst_tip_2_down_m"], values["cst_tip_4_down_m"], values["cst_tip_8_down_m"])
print("Tolerances are in tests/TOLERANCES.md. A match here is not a shell analysis.")
