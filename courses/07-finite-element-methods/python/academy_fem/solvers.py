# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Teaching elimination, plus NumPy and SciPy checks of the same matrix.

Element formulas stay in the element modules. These functions only operate
on matrices the package has already formed. No artificial stiffness is added.
"""


def zeros(count):
    return [[0.0 for _ in range(count)] for _ in range(count)]


def zero_vector(count):
    return [0.0 for _ in range(count)]


def matvec(matrix, vector):
    return [sum(matrix[row][col] * vector[col] for col in range(len(vector))) for row in range(len(matrix))]


def matmul(left, right):
    inner = len(right)
    return [
        [sum(left[row][k] * right[k][col] for k in range(inner)) for col in range(len(right[0]))]
        for row in range(len(left))
    ]


def transpose(matrix):
    return [list(column) for column in zip(*matrix)]


def scale_matrix(matrix, factor):
    return [[factor * value for value in row] for row in matrix]


def add_element(stiffness, dofs, element):
    for local_i, global_i in enumerate(dofs):
        for local_j, global_j in enumerate(dofs):
            stiffness[global_i][global_j] += element[local_i][local_j]


def solve_linear(matrix, rhs):
    """Gaussian elimination with partial pivoting.

    A pivot that is tiny beside the matrix entries means a rigid-body mode or
    too few supports. The solver stops. It does not insert a spring.
    """
    count = len(rhs)
    if len(matrix) != count or any(len(row) != count for row in matrix):
        raise ValueError("The matrix and the load vector do not have the same order.")
    scale = 0.0
    for row in matrix:
        for value in row:
            scale = max(scale, abs(value))
    augmented = [matrix[row][:] + [rhs[row]] for row in range(count)]
    for col in range(count):
        pivot_row = max(range(col, count), key=lambda row: abs(augmented[row][col]))
        pivot = augmented[pivot_row][col]
        if abs(pivot) <= 1e-12 * max(1.0, scale):
            raise ValueError(
                "The reduced stiffness is singular. The model can move as a rigid body, or a support is missing. No artificial spring is added."
            )
        if pivot_row != col:
            augmented[col], augmented[pivot_row] = augmented[pivot_row], augmented[col]
        for row in range(col + 1, count):
            factor = augmented[row][col] / augmented[col][col]
            for index in range(col, count + 1):
                augmented[row][index] -= factor * augmented[col][index]
    solution = [0.0] * count
    for row in range(count - 1, -1, -1):
        total = augmented[row][count]
        for col in range(row + 1, count):
            total -= augmented[row][col] * solution[col]
        solution[row] = total / augmented[row][row]
    return solution


_SINGULAR = (
    "The reduced stiffness is singular. The model can move as a rigid body, "
    "or a support is missing. No artificial spring is added."
)


def _square(matrix, rhs):
    """Return NumPy copies. The element modules still build the lists."""
    import numpy as np

    count = len(rhs)
    if len(matrix) != count or any(len(row) != count for row in matrix):
        raise ValueError("The matrix and the load vector do not have the same order.")
    coefficients = np.asarray(matrix, dtype=float)
    load = np.asarray(rhs, dtype=float)
    return coefficients, load


def residual_norm(matrix, solution, rhs):
    """Euclidean norm of K u - F, in the units of F."""
    import numpy as np

    coefficients, load = _square(matrix, rhs)
    gap = coefficients @ np.asarray(solution, dtype=float) - load
    return float(np.linalg.norm(gap))


def symmetry_gap(matrix):
    """Largest absolute difference between K and K transpose."""
    import numpy as np

    coefficients = np.asarray(matrix, dtype=float)
    if coefficients.size == 0:
        return 0.0
    return float(np.max(np.abs(coefficients - coefficients.T)))


def solve_dense_numpy(matrix, rhs):
    """Dense NumPy solve of a matrix this package already formed.

    NumPy does not build B, D, or ke. A singular matrix raises the same
    refusal as solve_linear. No spring is added.
    """
    import numpy as np

    coefficients, load = _square(matrix, rhs)
    try:
        solution = np.linalg.solve(coefficients, load)
    except np.linalg.LinAlgError as error:
        raise ValueError(_SINGULAR) from error
    return [float(value) for value in solution]


def solve_sparse(matrix, rhs):
    """SciPy sparse LU of the same dense teaching matrix.

    The storage is sparse. The entries are still the assembled element
    matrices. A singular factor is refused. No spring is added.
    """
    import numpy as np
    from scipy.sparse import csc_matrix
    from scipy.sparse.linalg import splu

    coefficients, load = _square(matrix, rhs)
    scale = 1.0
    if coefficients.size:
        scale = max(1.0, float(np.max(np.abs(coefficients))))
    try:
        factor = splu(csc_matrix(coefficients))
    except RuntimeError as error:
        raise ValueError(_SINGULAR) from error
    diagonal = np.abs(np.asarray(factor.U.diagonal(), dtype=float))
    if diagonal.size == 0 or float(np.min(diagonal)) <= 1e-12 * scale:
        raise ValueError(_SINGULAR)
    solution = factor.solve(load)
    return [float(value) for value in solution]
