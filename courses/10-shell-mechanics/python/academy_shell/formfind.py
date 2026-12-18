"""One free joint on two cables. Force density makes equilibrium linear.

Supports sit at x = 0 and x = L, both at z = 0. The free joint carries a vertical load.
The residual is the unbalanced force after the solve. It is not a shell stress.
"""

import math


def free_joint(length_m, density, load_z):
    if density <= 0 or length_m <= 0:
        raise ValueError("span and force density must be positive")
    # q (x_support - x) summed over the two cables, plus the applied load.
    # Unknowns are the free joint coordinates x and z.
    left = density
    right = density
    matrix = (
        (left + right, 0.0),
        (0.0, left + right),
    )
    rhs = (left * 0.0 + right * length_m, load_z)
    x = rhs[0] / matrix[0][0]
    z = rhs[1] / matrix[1][1]
    residual_x = left * (0.0 - x) + right * (length_m - x)
    residual_z = left * (0.0 - z) + right * (0.0 - z) + load_z
    return {
        "x_m": x,
        "z_m": z,
        "residual_n": math.hypot(residual_x, residual_z),
        "closed_z_m": load_z / (2.0 * density),
    }
