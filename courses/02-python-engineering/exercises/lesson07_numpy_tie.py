# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Array stresses for tie T1. The loop result has to agree."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b

tie = b.worked_tie()
forces_kN = np.array(b.LOAD_CASES_KN, dtype=float)
forces_N = forces_kN * 1000.0
area_m2 = tie["area_m2"]
stress_MPa = forces_N / area_m2 / 1.0e6
elongation_mm = (stress_MPa * 1.0e6 / tie["young_pa"]) * tie["length_m"] * 1000.0
loop = np.array(b.stresses_for_load_cases(area_m2, list(b.LOAD_CASES_KN)), dtype=float)
if not np.allclose(stress_MPa, loop, rtol=0.0, atol=1e-9):
    raise SystemExit("the array and the loop disagree")

areas_m2 = np.array([tie["area_m2"], 625.0e-6], dtype=float)
stress_grid = (forces_kN.reshape(1, -1) * 1000.0) / areas_m2.reshape(-1, 1) / 1.0e6
mask = stress_MPa > 30.0
chain = b.two_spring_chain(b.SPRING_K1_N_PER_M, b.SPRING_K2_N_PER_M, b.SPRING_F1_N, b.SPRING_F2_N)
stiffness = np.array(
    [[chain["k11"], chain["k12"]], [chain["k12"], chain["k22"]]],
    dtype=float,
)
displacement = np.array([chain["u1_m"], chain["u2_m"]], dtype=float)
recovered = stiffness @ displacement

print("shape", stress_MPa.shape)
print("stress_MPa", " ".join(b.format_number(value, 2) for value in stress_MPa))
print("above_30_kN", " ".join(b.format_number(value, 0) for value in forces_kN[mask]))
print("grid_shape", stress_grid.shape)
print("spring_force_N", " ".join(b.format_number(value, 3) for value in recovered))
print("condition", b.format_number(float(np.linalg.cond(stiffness)), 2))
print("one_tenth_sum", 0.1 + 0.2)
print("elongation_25_mm", b.format_number(float(elongation_mm[4]), 3))
