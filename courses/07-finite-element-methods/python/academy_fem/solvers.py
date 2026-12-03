# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Dense linear algebra for the teaching solver. No artificial stiffness is added."""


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
