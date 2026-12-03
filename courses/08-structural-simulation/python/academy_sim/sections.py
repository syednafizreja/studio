"""Section properties for the classroom rectangle.

The 50 mm by 200 mm rectangle is the Course 05 cross-section.
Strong-axis bending uses the 200 mm depth. Weak-axis bending uses the 50 mm depth.
"""

import math


WIDTH_M = 0.05
DEPTH_M = 0.20


def area(width=WIDTH_M, depth=DEPTH_M):
    return width * depth


def second_moment(width=WIDTH_M, depth=DEPTH_M):
    """Second moment about the axis through the centre, parallel to the width."""
    return width * depth**3 / 12.0


def weak_second_moment(width=WIDTH_M, depth=DEPTH_M):
    return depth * width**3 / 12.0


def euler_pinned(modulus, inertia, length, effective_factor=1.0):
    """Pinned-pinned Euler load, Pcr = pi^2 E I / (K L)^2.

    This is the analytical column. It is not a shell buckling load and it
    does not include shear deformation.
    """
    if length <= 0 or effective_factor <= 0:
        raise ValueError("Length and the effective-length factor must be positive.")
    return math.pi**2 * modulus * inertia / (effective_factor * length) ** 2
