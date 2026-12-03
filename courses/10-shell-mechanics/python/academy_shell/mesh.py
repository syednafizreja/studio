"""Structured cylinder patch. No Gmsh import. Node counts come from this loop."""

import math


def cylinder_patch(nu, nv, radius_m=4.0, length_m=8.0, phi_half_rad=0.5):
    """Return nodes and quad connectivity for a regular parameter grid.

    nu and nv are cell counts. The crown lies at phi = 0.
    """
    if nu < 1 or nv < 1:
        raise ValueError("cell counts must be positive")
    nodes = []
    for j in range(nv + 1):
        phi = -phi_half_rad + (2.0 * phi_half_rad) * j / nv
        for i in range(nu + 1):
            x = length_m * i / nu
            nodes.append((x, radius_m * math.sin(phi), radius_m * math.cos(phi)))
    quads = []
    for j in range(nv):
        for i in range(nu):
            a = j * (nu + 1) + i
            quads.append((a, a + 1, a + 1 + (nu + 1), a + (nu + 1)))
    return nodes, quads


def aspect_ratio(nu, nv, radius_m=4.0, length_m=8.0, phi_span_rad=1.0):
    """Longest parameter spacing divided by the shortest, both in metres."""
    dx = length_m / nu
    ds = radius_m * phi_span_rad / nv
    return max(dx, ds) / min(dx, ds)
