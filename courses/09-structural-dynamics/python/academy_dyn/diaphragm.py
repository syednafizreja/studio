"""Two frames joined by a spring. A rigid limit is a constraint, not a large number pasted in silence."""

from academy_dyn.constants import (
    DIAPHRAGM_FORCE_N,
    DIAPHRAGM_KA_N_PER_M,
    DIAPHRAGM_KB_N_PER_M,
    DIAPHRAGM_KD_N_PER_M,
)
from academy_dyn.mdof import solve_two


def flexible(stiffness_a=DIAPHRAGM_KA_N_PER_M, stiffness_b=DIAPHRAGM_KB_N_PER_M, diaphragm=DIAPHRAGM_KD_N_PER_M, force=DIAPHRAGM_FORCE_N):
    matrix = (
        (stiffness_a + diaphragm, -diaphragm),
        (-diaphragm, stiffness_b + diaphragm),
    )
    first, second = solve_two(matrix, (force, force))
    return {"u_a_m": first, "u_b_m": second, "diaphragm_n_per_m": diaphragm}


def rigid(stiffness_a=DIAPHRAGM_KA_N_PER_M, stiffness_b=DIAPHRAGM_KB_N_PER_M, force=DIAPHRAGM_FORCE_N):
    displacement = (2.0 * force) / (stiffness_a + stiffness_b)
    return {"u_m": displacement, "idealisation": "equal displacement"}
