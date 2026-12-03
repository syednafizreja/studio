"""Dense Gaussian elimination. The page twin uses the same partial pivot."""


def solve_linear(matrix, rhs):
    """Return x for A x = b. A is copied. A singular matrix raises ValueError."""
    n = len(rhs)
    if n == 0:
        return []
    if any(len(row) != n for row in matrix):
        raise ValueError("matrix is not square")
    m = [list(row) + [float(rhs[i])] for i, row in enumerate(matrix)]
    for col in range(n):
        pivot = max(range(col, n), key=lambda row: abs(m[row][col]))
        if abs(m[pivot][col]) <= 1e-14:
            raise ValueError("singular")
        if pivot != col:
            m[col], m[pivot] = m[pivot], m[col]
        scale = m[col][col]
        for row in range(col + 1, n):
            factor = m[row][col] / scale
            if factor == 0.0:
                continue
            for j in range(col, n + 1):
                m[row][j] -= factor * m[col][j]
    x = [0.0] * n
    for row in range(n - 1, -1, -1):
        total = m[row][n]
        for col in range(row + 1, n):
            total -= m[row][col] * x[col]
        x[row] = total / m[row][row]
    return x
