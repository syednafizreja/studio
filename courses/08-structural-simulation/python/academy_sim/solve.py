"""Small dense solver for teaching models.

Partial pivoting is the whole method. A zero pivot means a missing support.
No spring is added.
"""

PIVOT_TOL = 1e-12


class SingularSystem(Exception):
    """The free stiffness has no usable pivot."""


def solve_linear(matrix, rhs):
    """Return the solution of a square system. The inputs are not modified."""
    n = len(rhs)
    if n == 0:
        return []
    if any(len(row) != n for row in matrix):
        raise ValueError("The matrix must be square and match the load.")
    table = [list(row) + [rhs[i]] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot_row = max(range(col, n), key=lambda row: abs(table[row][col]))
        if abs(table[pivot_row][col]) <= PIVOT_TOL:
            raise SingularSystem("A free degree of freedom has no stiffness. No spring was added.")
        table[col], table[pivot_row] = table[pivot_row], table[col]
        pivot = table[col][col]
        for j in range(col, n + 1):
            table[col][j] /= pivot
        for row in range(n):
            if row == col:
                continue
            factor = table[row][col]
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                table[row][j] -= factor * table[col][j]
    return [table[i][n] for i in range(n)]


def apply_supports(stiffness, applied, prescribed):
    """Solve K u = applied, with prescribed displacements.

    The returned reaction is K u - applied. On a fixed degree of freedom
    that is the force the support exerts on the model. A positive value
    acts in the positive coordinate direction.
    """
    size = len(applied)
    free = [dof for dof in range(size) if dof not in prescribed]
    reduced = []
    load = []
    for row in free:
        load.append(applied[row] - sum(stiffness[row][col] * prescribed[col] for col in prescribed))
        reduced.append([stiffness[row][col] for col in free])
    try:
        free_values = solve_linear(reduced, load)
    except SingularSystem:
        raise
    displacement = [0.0] * size
    for dof, value in prescribed.items():
        displacement[dof] = value
    for slot, dof in enumerate(free):
        displacement[dof] = free_values[slot]
    reaction = []
    for row in range(size):
        internal = sum(stiffness[row][col] * displacement[col] for col in range(size))
        reaction.append(internal - applied[row])
    return displacement, reaction
