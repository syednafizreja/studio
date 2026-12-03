# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Kff uf = Ff - Kfc uc. Reactions are K u - F on the whole system."""

from academy_fem.solvers import matvec, solve_linear


def solve_system(stiffness, force, prescribed):
    """prescribed maps a degree of freedom to its value.

    The returned reaction is the extra nodal force required to enforce those
    values. A positive reaction component acts in the positive coordinate direction.
    """
    count = len(force)
    if any(dof < 0 or dof >= count for dof in prescribed):
        raise ValueError("A prescribed degree of freedom is outside the system.")
    free = [dof for dof in range(count) if dof not in prescribed]
    reduced = [[stiffness[row][col] for col in free] for row in free]
    reduced_force = []
    for row in free:
        value = force[row]
        for col, imposed in prescribed.items():
            value -= stiffness[row][col] * imposed
        reduced_force.append(value)
    free_values = solve_linear(reduced, reduced_force) if free else []
    displacement = [0.0] * count
    for dof, imposed in prescribed.items():
        displacement[dof] = imposed
    for local, dof in enumerate(free):
        displacement[dof] = free_values[local]
    reaction = matvec(stiffness, displacement)
    for dof in range(count):
        reaction[dof] -= force[dof]
    return {
        "displacement": displacement,
        "reaction": reaction,
        "free": free,
        "reduced_force": reduced_force,
    }
