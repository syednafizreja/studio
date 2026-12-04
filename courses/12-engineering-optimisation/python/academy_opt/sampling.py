"""Latin hypercube samples inside the classroom bounds."""

from __future__ import annotations

import numpy as np
from scipy.stats import qmc

from academy_opt.design_space import from_unit_square


def latin_hypercube(count: int, seed: int) -> np.ndarray:
    """Return count rows of (breadth_m, depth_m).

    SciPy's Latin hypercube places one point in each stratum of each axis.
    The seed fixes the draw. This is not a claim that the strata are optimal.
    """
    if count < 2:
        raise ValueError("a hypercube sample needs at least two designs")
    sampler = qmc.LatinHypercube(d=2, seed=int(seed))
    unit = sampler.random(n=int(count))
    rows = [from_unit_square(float(u_b), float(u_d)) for u_b, u_d in unit]
    return np.asarray(rows, dtype=float)


def factorial_corners() -> np.ndarray:
    """The two-level full factorial used in the classroom count of 4."""
    return np.asarray(
        [[0.10, 0.20], [0.10, 0.45], [0.18, 0.20], [0.18, 0.45]],
        dtype=float,
    )
