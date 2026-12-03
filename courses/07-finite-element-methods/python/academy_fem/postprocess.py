# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Recovery after the displacement solve. The names are the lesson names."""

from academy_fem.elements.bar1d import strain as bar_strain
from academy_fem.elements.bar1d import stress as bar_stress
from academy_fem.elements.cst2d import stress as cst_stress
from academy_fem.elements.truss2d import axial_force


def bar_response(modulus_pa, area_m2, length_m, end_displacements):
    axial_strain = bar_strain(length_m, end_displacements)
    return {
        "strain": axial_strain,
        "stress_pa": bar_stress(modulus_pa, length_m, end_displacements),
        "force_n": bar_stress(modulus_pa, length_m, end_displacements) * area_m2,
    }


def truss_response(members, displacement):
    forces = []
    for member in members:
        node_i, node_j = member["nodes"]
        local = [
            displacement[2 * node_i],
            displacement[2 * node_i + 1],
            displacement[2 * node_j],
            displacement[2 * node_j + 1],
        ]
        x1, y1 = member["xy"][0]
        x2, y2 = member["xy"][1]
        forces.append(
            axial_force(x1, y1, x2, y2, member["modulus_pa"], member["area_m2"], local)
        )
    return forces


def continuum_response(mesh, displacement, modulus_pa, poisson, model="stress"):
    stresses = []
    for triangle in mesh["triangles"]:
        points = [mesh["nodes"][node] for node in triangle]
        local = []
        for node in triangle:
            local.extend((displacement[2 * node], displacement[2 * node + 1]))
        stresses.append(cst_stress(points, local, modulus_pa, poisson, model))
    return stresses
