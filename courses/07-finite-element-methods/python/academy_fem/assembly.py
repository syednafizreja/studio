# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Scatter element matrices into a global system. Nothing is solved here."""

from academy_fem.solvers import add_element, zero_vector, zeros


def start(dof_count):
    return zeros(dof_count), zero_vector(dof_count)


def contribute(stiffness, force, dofs, element_stiffness, element_force=None):
    add_element(stiffness, dofs, element_stiffness)
    if element_force is None:
        return
    for local, dof in enumerate(dofs):
        force[dof] += element_force[local]
