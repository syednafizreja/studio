# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching model for Course 04. The same relations are in js/linalg.js.
# A chain of axial springs is not a finite-element program and not a building.

"""Small linear algebra for one pedagogical spring chain.

Symbols used throughout
    A, K     coefficient matrix, or stiffness matrix, entries in N/m when it is K
    x, u     unknown vector, displacements in m when it is u
    b, F     right-hand side, forces in N when it is F
    L, U     unit lower triangular factor and upper triangular factor
    P        permutation that records row exchanges
    r        residual b - A x
    cond     condition number
    lam      eigenvalue
    phi      eigenvector or mode shape
    omega    natural circular frequency in rad/s
"""

from __future__ import annotations

import math

STIFFNESS_N_PER_M = 100.0
END_LOAD_N = 10.0
PIVOT_TOL = 1e-12
STOP_TOL = 1e-8


class SingularSystem(ValueError):
    """The square system does not have one unique solution."""


def shape(matrix):
    """Return (rows, columns). Every row must have the same length."""
    if not matrix or not isinstance(matrix[0], list):
        raise ValueError("A matrix needs at least one row of numbers.")
    columns = len(matrix[0])
    if columns == 0 or any(len(row) != columns for row in matrix):
        raise ValueError("Every row must have the same positive length.")
    return len(matrix), columns


def copy_matrix(matrix):
    return [row[:] for row in matrix]


def zeros(rows, columns):
    return [[0.0 for _ in range(columns)] for _ in range(rows)]


def identity(n):
    return [[1.0 if i == j else 0.0 for j in range(n)] for i in range(n)]


def transpose(matrix):
    rows, columns = shape(matrix)
    return [[matrix[i][j] for i in range(rows)] for j in range(columns)]


def scale(alpha, matrix):
    return [[alpha * value for value in row] for row in matrix]


def add(left, right):
    rows, columns = shape(left)
    other = shape(right)
    if (rows, columns) != other:
        raise ValueError(f"Cannot add shapes {rows}x{columns} and {other[0]}x{other[1]}.")
    return [[left[i][j] + right[i][j] for j in range(columns)] for i in range(rows)]


def subtract(left, right):
    return add(left, scale(-1.0, right))


def matmul(left, right):
    """Row-column product. The inner dimensions must agree. Order matters."""
    rows, inner = shape(left)
    inner_right, columns = shape(right)
    if inner != inner_right:
        raise ValueError(f"Inner dimensions {inner} and {inner_right} do not agree.")
    product = zeros(rows, columns)
    for i in range(rows):
        for k in range(inner):
            aik = left[i][k]
            for j in range(columns):
                product[i][j] += aik * right[k][j]
    return product


def matvec(matrix, vector):
    rows, columns = shape(matrix)
    if len(vector) != columns:
        raise ValueError("The vector length must equal the number of columns.")
    return [sum(matrix[i][j] * vector[j] for j in range(columns)) for i in range(rows)]


def dot(left, right):
    if len(left) != len(right) or not left:
        raise ValueError("A dot product needs two vectors of the same positive length.")
    total = 0.0
    for i in range(len(left)):
        total += left[i] * right[i]
    return total


def norm2(vector):
    return math.sqrt(dot(vector, vector))


def residual(matrix, solution, rhs):
    """r = b - A x. A small r means the equations are almost satisfied."""
    got = matvec(matrix, solution)
    return [rhs[i] - got[i] for i in range(len(rhs))]


def norm1(matrix):
    """Maximum absolute column sum."""
    rows, columns = shape(matrix)
    best = 0.0
    for j in range(columns):
        total = sum(abs(matrix[i][j]) for i in range(rows))
        if total > best:
            best = total
    return best


def norm_inf(matrix):
    """Maximum absolute row sum."""
    best = 0.0
    for row in matrix:
        total = sum(abs(value) for value in row)
        if total > best:
            best = total
    return best


def norm_frobenius(matrix):
    total = 0.0
    for row in matrix:
        for value in row:
            total += value * value
    return math.sqrt(total)


def is_symmetric(matrix, tol=1e-12):
    rows, columns = shape(matrix)
    if rows != columns:
        return False
    for i in range(rows):
        for j in range(i):
            if abs(matrix[i][j] - matrix[j][i]) > tol:
                return False
    return True


def _pivot_row(matrix, start, column):
    """First row, at or below start, with the largest absolute entry in column."""
    chosen = start
    for i in range(start + 1, len(matrix)):
        if abs(matrix[i][column]) > abs(matrix[chosen][column]):
            chosen = i
    return chosen


def gaussian_solve(matrix, rhs, pivoting=True, tol=PIVOT_TOL):
    """Solve a square system by elimination and back substitution.

    Returns the solution vector. Raises SingularSystem when a pivot is
    numerically zero, which covers no solution and infinitely many solutions.
    The caller must look at the rows to tell those two cases apart.
    """
    n, columns = shape(matrix)
    if n != columns or len(rhs) != n:
        raise ValueError("This elimination solves one square system.")
    augmented = [matrix[i][:] + [rhs[i]] for i in range(n)]
    for k in range(n):
        if pivoting:
            pivot = _pivot_row(augmented, k, k)
            if pivot != k:
                augmented[k], augmented[pivot] = augmented[pivot], augmented[k]
        if abs(augmented[k][k]) <= tol:
            raise SingularSystem("A pivot is numerically zero. There is no unique solution.")
        for i in range(k + 1, n):
            factor = augmented[i][k] / augmented[k][k]
            for j in range(k, n + 1):
                augmented[i][j] -= factor * augmented[k][j]
    solution = [0.0] * n
    for i in range(n - 1, -1, -1):
        total = augmented[i][n]
        for j in range(i + 1, n):
            total -= augmented[i][j] * solution[j]
        solution[i] = total / augmented[i][i]
    return solution


def elimination_frames(matrix, rhs, pivoting=True, tol=PIVOT_TOL):
    """Augmented matrices after the start and after each column is cleared.

    A frame is {"title": str, "rows": list}. The last column is the right-hand side.
    """
    n, columns = shape(matrix)
    if n != columns or len(rhs) != n:
        raise ValueError("Frames are built for one square system.")
    augmented = [matrix[i][:] + [rhs[i]] for i in range(n)]
    frames = [{"title": "Augmented matrix", "rows": copy_matrix(augmented)}]
    for k in range(n - 1):
        if pivoting:
            pivot = _pivot_row(augmented, k, k)
            if pivot != k:
                augmented[k], augmented[pivot] = augmented[pivot], augmented[k]
                frames.append({"title": f"Swap row {k + 1} with row {pivot + 1}", "rows": copy_matrix(augmented)})
        if abs(augmented[k][k]) <= tol:
            frames.append({"title": "Zero pivot. Stop.", "rows": copy_matrix(augmented)})
            return frames
        for i in range(k + 1, n):
            factor = augmented[i][k] / augmented[k][k]
            if factor == 0.0:
                continue
            for j in range(k, n + 1):
                augmented[i][j] -= factor * augmented[k][j]
        frames.append({"title": f"Clear column {k + 1} below the pivot", "rows": copy_matrix(augmented)})
    return frames


def classify_system(matrix, rhs, tol=1e-9):
    """Return 'unique', 'infinite', or 'none' for a square system."""
    n, columns = shape(matrix)
    if n != columns or len(rhs) != n:
        raise ValueError("Classification here is for a square system.")
    augmented = [matrix[i][:] + [rhs[i]] for i in range(n)]
    pivot_col = [-1] * n
    row = 0
    for column in range(n):
        if row >= n:
            break
        pivot = _pivot_row(augmented, row, column)
        if abs(augmented[pivot][column]) <= tol:
            continue
        if pivot != row:
            augmented[row], augmented[pivot] = augmented[pivot], augmented[row]
        scale_by = augmented[row][column]
        for j in range(column, n + 1):
            augmented[row][j] /= scale_by
        for i in range(n):
            if i == row:
                continue
            factor = augmented[i][column]
            if abs(factor) <= tol:
                continue
            for j in range(column, n + 1):
                augmented[i][j] -= factor * augmented[row][j]
        pivot_col[row] = column
        row += 1
    for i in range(n):
        left = sum(abs(augmented[i][j]) for j in range(n))
        if left <= tol and abs(augmented[i][n]) > tol:
            return "none"
    pivots = sum(1 for column in pivot_col if column >= 0)
    if pivots == n:
        return "unique"
    return "infinite"


def lu_factor(matrix, pivoting=True, tol=PIVOT_TOL):
    """Doolittle factorisation. Returns L, U, pivots, swaps.

    pivots[i] is the original row now sitting in position i.
    PA = LU, where P is the permutation matrix of those row moves.
    det(A) = sign * product of the diagonal of U, with sign = (-1) ** swaps,
    when every pivot is nonzero.
    """
    n, columns = shape(matrix)
    if n != columns:
        raise ValueError("LU here factors a square matrix.")
    upper = copy_matrix(matrix)
    lower = identity(n)
    pivots = list(range(n))
    swaps = 0
    for k in range(n):
        if pivoting:
            pivot = _pivot_row(upper, k, k)
            if abs(upper[pivot][k]) <= tol:
                raise SingularSystem("LU met a zero pivot.")
            if pivot != k:
                upper[k], upper[pivot] = upper[pivot], upper[k]
                pivots[k], pivots[pivot] = pivots[pivot], pivots[k]
                for j in range(k):
                    lower[k][j], lower[pivot][j] = lower[pivot][j], lower[k][j]
                swaps += 1
        elif abs(upper[k][k]) <= tol:
            raise SingularSystem("LU met a zero pivot.")
        for i in range(k + 1, n):
            lower[i][k] = upper[i][k] / upper[k][k]
            for j in range(k, n):
                upper[i][j] -= lower[i][k] * upper[k][j]
    for i in range(n):
        for j in range(i):
            upper[i][j] = 0.0
        lower[i][i] = 1.0
        for j in range(i + 1, n):
            lower[i][j] = 0.0
    return lower, upper, pivots, swaps


def permutation_matrix(pivots):
    n = len(pivots)
    matrix = zeros(n, n)
    for i, source in enumerate(pivots):
        matrix[i][source] = 1.0
    return matrix


def forward_substitution(lower, rhs):
    n = len(rhs)
    y = [0.0] * n
    for i in range(n):
        total = rhs[i]
        for j in range(i):
            total -= lower[i][j] * y[j]
        y[i] = total / lower[i][i]
    return y


def back_substitution(upper, rhs):
    n = len(rhs)
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        total = rhs[i]
        for j in range(i + 1, n):
            total -= upper[i][j] * x[j]
        x[i] = total / upper[i][i]
    return x


def apply_pivots(vector, pivots):
    return [vector[index] for index in pivots]


def lu_solve(matrix, rhs):
    lower, upper, pivots, _swaps = lu_factor(matrix, pivoting=True)
    y = forward_substitution(lower, apply_pivots(rhs, pivots))
    return back_substitution(upper, y)


def determinant(matrix):
    """Determinant from LU. Zero when a pivot vanishes."""
    try:
        _lower, upper, _pivots, swaps = lu_factor(matrix, pivoting=True)
    except SingularSystem:
        return 0.0
    det = -1.0 if swaps % 2 else 1.0
    for i in range(len(upper)):
        det *= upper[i][i]
    return det


def rank(matrix, tol=1e-9):
    """Number of nonzero pivots, for a square matrix."""
    n, columns = shape(matrix)
    if n != columns:
        raise ValueError("Rank here is counted on a square matrix.")
    upper = copy_matrix(matrix)
    found = 0
    row = 0
    for column in range(n):
        if row >= n:
            break
        pivot = _pivot_row(upper, row, column)
        if abs(upper[pivot][column]) <= tol:
            continue
        if pivot != row:
            upper[row], upper[pivot] = upper[pivot], upper[row]
        for i in range(row + 1, n):
            factor = upper[i][column] / upper[row][column]
            for j in range(column, n):
                upper[i][j] -= factor * upper[row][j]
        found += 1
        row += 1
    return found


def inverse(matrix):
    """Solve A X = I one column at a time. Prefer a solve in real work."""
    n, columns = shape(matrix)
    if n != columns:
        raise ValueError("Only a square matrix can have an inverse.")
    columns_of_inverse = []
    eye = identity(n)
    for j in range(n):
        column = [eye[i][j] for i in range(n)]
        columns_of_inverse.append(gaussian_solve(matrix, column))
    return transpose(columns_of_inverse)


def condition_1(matrix):
    """1-norm condition number ||A||_1 ||A^{-1}||_1."""
    return norm1(matrix) * norm1(inverse(matrix))


def symmetric_eigenvalues(matrix):
    """Closed-form eigenvalues of a 2 by 2 symmetric matrix, largest first."""
    rows, columns = shape(matrix)
    if rows != 2 or columns != 2 or abs(matrix[0][1] - matrix[1][0]) > 1e-12:
        raise ValueError("This formula is only the 2 by 2 symmetric case.")
    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[1][1]
    half = 0.5 * (a + c)
    root = math.sqrt((0.5 * (a - c)) ** 2 + b * b)
    return [half + root, half - root]


def condition_2_symmetric(matrix):
    """Ratio of the extreme absolute eigenvalues. The matrix must be symmetric."""
    large, small = symmetric_eigenvalues(matrix)
    if abs(small) <= PIVOT_TOL:
        raise SingularSystem("The smaller eigenvalue is numerically zero.")
    return abs(large) / abs(small)


def eigenvector_symmetric(matrix, eigenvalue):
    """One eigenvector of a 2 by 2 symmetric matrix, not normalised."""
    b = matrix[0][1]
    if abs(b) <= PIVOT_TOL:
        if abs(matrix[0][0] - eigenvalue) <= 1e-8:
            return [1.0, 0.0]
        return [0.0, 1.0]
    return [b, eigenvalue - matrix[0][0]]


def power_iteration(matrix, guesses, steps):
    """Largest-magnitude eigenvalue by repeated multiplication. Not a general solver."""
    vector = guesses[:]
    length = norm2(vector)
    if length == 0.0:
        raise ValueError("The starting vector must be nonzero.")
    vector = [value / length for value in vector]
    rayleigh = 0.0
    for _ in range(steps):
        product = matvec(matrix, vector)
        length = norm2(product)
        if length <= PIVOT_TOL:
            raise SingularSystem("Power iteration collapsed to zero.")
        vector = [value / length for value in product]
        rayleigh = dot(vector, matvec(matrix, vector))
    return rayleigh, vector


def gram_schmidt(matrix):
    """Classical Gram-Schmidt. Columns of A become Q and R with A = Q R.

    matrix has full column rank. Q has the same shape. R is square.
    """
    rows, columns = shape(matrix)
    q_columns = []
    r = zeros(columns, columns)
    for j in range(columns):
        v = [matrix[i][j] for i in range(rows)]
        for i in range(j):
            r[i][j] = sum(q_columns[i][k] * v[k] for k in range(rows))
            for k in range(rows):
                v[k] -= r[i][j] * q_columns[i][k]
        r[j][j] = norm2(v)
        if r[j][j] <= PIVOT_TOL:
            raise SingularSystem("Gram-Schmidt met a dependent column.")
        q_columns.append([value / r[j][j] for value in v])
    q = [[q_columns[j][i] for j in range(columns)] for i in range(rows)]
    return q, r


def least_squares_normal(matrix, rhs):
    """Solve A^T A x = A^T b. A has more rows than columns and full column rank."""
    rows, columns = shape(matrix)
    if len(rhs) != rows or columns >= rows:
        raise ValueError("Normal equations here are for a tall full-rank matrix.")
    gram = matmul(transpose(matrix), matrix)
    projected = matvec(transpose(matrix), rhs)
    return gaussian_solve(gram, projected, pivoting=True)


def least_squares_qr(matrix, rhs):
    """Minimise ||A x - b||_2 using A = Q R and back substitution on R."""
    q, r = gram_schmidt(matrix)
    projected = matvec(transpose(q), rhs)
    return back_substitution(r, projected)


def svd_thin(matrix):
    """Economy SVD of a matrix with exactly two columns.

    Returns U (m by 2), singular values (length 2, descending), V (2 by 2).
    A zero singular value is kept, so rank deficiency stays visible.
    """
    _rows, columns = shape(matrix)
    if columns != 2:
        raise ValueError("This SVD is the two-column teaching case.")
    gram = matmul(transpose(matrix), matrix)
    values = symmetric_eigenvalues(gram)
    vectors = []
    sigmas = []
    for value in values:
        sigma = math.sqrt(value) if value > 0.0 else 0.0
        vector = eigenvector_symmetric(gram, value)
        length = norm2(vector)
        vectors.append([entry / length for entry in vector])
        sigmas.append(sigma)
    # Orient the basis so the first entry of each vector is positive when it can be.
    for j in range(2):
        if vectors[j][0] < 0.0:
            vectors[j] = [-entry for entry in vectors[j]]
    v = [[vectors[0][0], vectors[1][0]], [vectors[0][1], vectors[1][1]]]
    u_columns = []
    for j in range(2):
        image = matvec(matrix, [v[0][j], v[1][j]])
        if sigmas[j] <= PIVOT_TOL:
            u_columns.append([0.0 for _ in image])
        else:
            u_columns.append([entry / sigmas[j] for entry in image])
    u = [[u_columns[0][i], u_columns[1][i]] for i in range(len(u_columns[0]))]
    return u, sigmas, v


def least_squares_svd(matrix, rhs):
    """x = V Σ^{+} U^T b, dropping a numerically zero singular value."""
    u, sigmas, v = svd_thin(matrix)
    utb = matvec(transpose(u), rhs)
    coefficients = []
    for j in range(2):
        if sigmas[j] <= 1e-10:
            coefficients.append(0.0)
        else:
            coefficients.append(utb[j] / sigmas[j])
    return matvec(v, coefficients)


def spring_local(stiffness):
    """Axial spring stiffness in the two end displacements. k is in N/m."""
    if stiffness <= 0.0:
        raise ValueError("A classroom spring stiffness is positive.")
    return [[stiffness, -stiffness], [-stiffness, stiffness]]


def assemble_chain(stiffnesses):
    """Global matrix of springs in a line. Node i connects to node i + 1.

    Degree of freedom i is the axial displacement of node i, in metres.
    The matrix includes the end nodes before any support is applied.
    """
    count = len(stiffnesses)
    nodes = count + 1
    global_matrix = zeros(nodes, nodes)
    for member, stiffness in enumerate(stiffnesses):
        local = spring_local(stiffness)
        dofs = (member, member + 1)
        for i in range(2):
            for j in range(2):
                global_matrix[dofs[i]][dofs[j]] += local[i][j]
    return global_matrix


def reduce_fixed_left(matrix, loads):
    """Delete degree of freedom 0. The left node is held at zero displacement."""
    reduced = [row[1:] for row in matrix[1:]]
    return reduced, loads[1:]


def reaction_at_fixed_left(full, displacements):
    """Force the support must apply so the fixed node stays put. In newtons."""
    return sum(full[0][j] * displacements[j] for j in range(len(displacements)))


def classroom_chain(members):
    """Equal springs of 100 N/m, 10 N at the free end, left node fixed.

    Returns the full matrix, the reduced matrix, the reduced load, and u
    including the fixed zero. This is an educational chain, not a frame.
    """
    if members < 1:
        raise ValueError("The chain needs at least one spring.")
    full = assemble_chain([STIFFNESS_N_PER_M] * members)
    loads = [0.0] * (members + 1)
    loads[-1] = END_LOAD_N
    reduced, reduced_load = reduce_fixed_left(full, loads)
    free = gaussian_solve(reduced, reduced_load)
    displacements = [0.0] + free
    return full, reduced, reduced_load, displacements


def coo_entries(matrix, tol=0.0):
    """Coordinate triples (row, column, value), zero-based, skipping zeros."""
    triples = []
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if abs(value) > tol:
                triples.append((i, j, value))
    return triples


def csr_from_coo(triples, rows):
    """Compressed sparse row: values, column indices, and row pointers."""
    ordered = sorted(triples, key=lambda item: (item[0], item[1]))
    values = [item[2] for item in ordered]
    columns = [item[1] for item in ordered]
    pointers = [0]
    cursor = 0
    for row in range(rows):
        while cursor < len(ordered) and ordered[cursor][0] == row:
            cursor += 1
        pointers.append(cursor)
    return values, columns, pointers


def sparse_matvec(values, columns, pointers, vector):
    result = []
    for row in range(len(pointers) - 1):
        total = 0.0
        for index in range(pointers[row], pointers[row + 1]):
            total += values[index] * vector[columns[index]]
        result.append(total)
    return result


def bandwidth(matrix, tol=0.0):
    """max |i - j| over nonzero entries. A tridiagonal chain has bandwidth 1."""
    found = 0
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if abs(value) > tol:
                gap = abs(i - j)
                if gap > found:
                    found = gap
    return found


def jacobi(matrix, rhs, tol=STOP_TOL, max_steps=80):
    """Jacobi iteration from the zero vector. Returns x, steps, residual norm."""
    n = len(rhs)
    x = [0.0] * n
    for step in range(1, max_steps + 1):
        updated = [0.0] * n
        for i in range(n):
            total = rhs[i]
            for j in range(n):
                if j != i:
                    total -= matrix[i][j] * x[j]
            if abs(matrix[i][i]) <= PIVOT_TOL:
                raise SingularSystem("Jacobi needs a nonzero diagonal.")
            updated[i] = total / matrix[i][i]
        x = updated
        error = norm2(residual(matrix, x, rhs))
        if error <= tol:
            return x, step, error
    return x, max_steps, norm2(residual(matrix, x, rhs))


def gauss_seidel(matrix, rhs, tol=STOP_TOL, max_steps=80):
    """Gauss-Seidel iteration from the zero vector."""
    n = len(rhs)
    x = [0.0] * n
    for step in range(1, max_steps + 1):
        for i in range(n):
            total = rhs[i]
            for j in range(n):
                if j != i:
                    total -= matrix[i][j] * x[j]
            if abs(matrix[i][i]) <= PIVOT_TOL:
                raise SingularSystem("Gauss-Seidel needs a nonzero diagonal.")
            x[i] = total / matrix[i][i]
        error = norm2(residual(matrix, x, rhs))
        if error <= tol:
            return x, step, error
    return x, max_steps, norm2(residual(matrix, x, rhs))


def conjugate_gradient(matrix, rhs, tol=STOP_TOL, max_steps=80):
    """Conjugate gradient for a symmetric positive-definite matrix only."""
    if not is_symmetric(matrix):
        raise ValueError("Conjugate gradient is not used here on a nonsymmetric matrix.")
    n = len(rhs)
    x = [0.0] * n
    r = rhs[:]
    p = rhs[:]
    rr = dot(r, r)
    initial = math.sqrt(rr)
    if initial <= tol:
        return x, 0, initial
    for step in range(1, max_steps + 1):
        ap = matvec(matrix, p)
        curvature = dot(p, ap)
        if curvature <= PIVOT_TOL:
            raise ValueError("The search direction is not positive definite. Conjugate gradient stops.")
        alpha = rr / curvature
        for i in range(n):
            x[i] += alpha * p[i]
            r[i] -= alpha * ap[i]
        rr_new = dot(r, r)
        error = math.sqrt(rr_new)
        if error <= tol:
            return x, step, error
        beta = rr_new / rr
        for i in range(n):
            p[i] = r[i] + beta * p[i]
        rr = rr_new
    return x, max_steps, math.sqrt(rr)


def jacobi_preconditioned_symmetric(matrix):
    """D^{-1/2} A D^{-1/2}. Symmetry is kept. D is the diagonal of A."""
    n, _columns = shape(matrix)
    scaled = zeros(n, n)
    diag = []
    for i in range(n):
        if matrix[i][i] <= 0.0:
            raise ValueError("Jacobi scaling here needs a positive diagonal.")
        diag.append(math.sqrt(matrix[i][i]))
    for i in range(n):
        for j in range(n):
            scaled[i][j] = matrix[i][j] / (diag[i] * diag[j])
    return scaled


def trapezoid(function, left, right, panels):
    """Composite trapezoidal rule. panels is the number of intervals."""
    if panels < 1:
        raise ValueError("Trapezoidal quadrature needs at least one panel.")
    step = (right - left) / panels
    total = 0.5 * (function(left) + function(right))
    for i in range(1, panels):
        total += function(left + i * step)
    return total * step


def simpson(function, left, right, panels):
    """Composite Simpson rule. panels must be even."""
    if panels < 2 or panels % 2:
        raise ValueError("Simpson's rule needs a positive even number of panels.")
    step = (right - left) / panels
    total = function(left) + function(right)
    for i in range(1, panels):
        weight = 4.0 if i % 2 else 2.0
        total += weight * function(left + i * step)
    return total * step / 3.0


def gauss_legendre(function, left, right, points):
    """Gauss-Legendre on [left, right] with 1, 2, or 3 points.

    Nodes on [-1, 1] are mapped by x = mid + half * xi.
    The weight is multiplied by half because dx = half d(xi).
    """
    if points == 1:
        nodes = [0.0]
        weights = [2.0]
    elif points == 2:
        node = 1.0 / math.sqrt(3.0)
        nodes = [-node, node]
        weights = [1.0, 1.0]
    elif points == 3:
        node = math.sqrt(3.0 / 5.0)
        nodes = [-node, 0.0, node]
        weights = [5.0 / 9.0, 8.0 / 9.0, 5.0 / 9.0]
    else:
        raise ValueError("This course implements one, two, and three Gauss points.")
    mid = 0.5 * (left + right)
    half = 0.5 * (right - left)
    total = 0.0
    for xi, weight in zip(nodes, weights):
        total += weight * function(mid + half * xi) * half
    return total


def beam_reactions():
    """Simply supported span. 12 kN downward, 2 m from the left, span 6 m.

    Sum of vertical force: R1 + R2 = 12.
    Moment about the left support: 6 R2 = 12 * 2.
    Reactions are in kilonewtons, upward positive. This is a particle-free
    statics example, not the spring chain.
    """
    span = 6.0
    load = 12.0
    arm = 2.0
    right = load * arm / span
    left = load - right
    return left, right


def noncommuting_pair():
    """Two shears whose product depends on order. Entries are dimensionless."""
    first = [[1.0, 1.0], [0.0, 1.0]]
    second = [[1.0, 0.0], [1.0, 1.0]]
    return matmul(first, second), matmul(second, first)


def ill_conditioned_pair():
    """Integer matrix with a small determinant, and a harmless identity.

    B = [[100, 100], [100, 101]], det = 100.
    The identity has condition number 1.
    """
    mild = [[100.0, 100.0], [100.0, 101.0]]
    harmless = identity(2)
    return mild, harmless


def forward_error_example():
    """A residual of 1/1024 with an error of length sqrt(2).

    A = [[1, 1], [1, 1 + 1/1024]], b = [2, 2 + 1/1024], true x = [1, 1].
    The guess [0, 2] satisfies the first equation and misses the second by 1/1024.
    """
    eps = 1.0 / 1024.0
    matrix = [[1.0, 1.0], [1.0, 1.0 + eps]]
    rhs = [2.0, 2.0 + eps]
    true = [1.0, 1.0]
    guess = [0.0, 2.0]
    gap = [true[i] - guess[i] for i in range(2)]
    return norm2(residual(matrix, guess, rhs)), norm2(gap)


def line_fit_data():
    """Three points (0, 1), (1, 2), (2, 2). The line is intercept + slope * t."""
    matrix = [[1.0, 0.0], [1.0, 1.0], [1.0, 2.0]]
    rhs = [1.0, 2.0, 2.0]
    return matrix, rhs


def modal_pair():
    """Two unit masses and the two-spring chain. M is the identity.

    K phi = omega^2 M phi. Masses are 1 kg. Springs are 100 N/m.
    This is not a verified building mode.
    """
    _full, reduced, _load, _u = classroom_chain(2)
    mass = identity(2)
    values = symmetric_eigenvalues(reduced)
    modes = []
    for value in values:
        raw = eigenvector_symmetric(reduced, value)
        # Report the ratio phi2 / phi1. The lower mode is the second value.
        if abs(raw[0]) <= PIVOT_TOL:
            ratio = math.inf
        else:
            ratio = raw[1] / raw[0]
        modes.append(ratio)
    omegas = [math.sqrt(value) for value in values]
    return reduced, mass, values, omegas, modes


def _chop_norm(mantissa, exponent, digits=3):
    """Keep `digits` significant decimal digits, chopping toward zero."""
    if mantissa == 0:
        return 0, 0
    sign = 1 if mantissa > 0 else -1
    mantissa = abs(mantissa)
    limit = 10 ** digits
    floor = 10 ** (digits - 1)
    while mantissa >= limit:
        mantissa //= 10
        exponent += 1
    while mantissa < floor:
        mantissa *= 10
        exponent -= 1
    return sign * mantissa, exponent


def _chop_mul(left, right, digits=3):
    return _chop_norm(left[0] * right[0], left[1] + right[1], digits)


def _chop_div(left, right, digits=3):
    if right[0] == 0:
        raise ZeroDivisionError("Chopped division by zero.")
    sign = 1 if left[0] * right[0] > 0 else -1
    quotient = (abs(left[0]) * (10 ** digits)) // abs(right[0])
    return _chop_norm(sign * quotient, left[1] - right[1] - digits, digits)


def _chop_add(left, right, digits=3):
    if left[0] == 0:
        return right
    if right[0] == 0:
        return left
    if left[1] < right[1]:
        left, right = right, left
    shift = left[1] - right[1]
    if shift > digits + 1:
        shifted = 0
    else:
        sign = 1 if right[0] > 0 else -1
        shifted = sign * (abs(right[0]) // (10 ** shift))
    return _chop_norm(left[0] + shifted, left[1], digits)


def _chop_sub(left, right, digits=3):
    return _chop_add(left, (-right[0], right[1]), digits)


def chopped_elimination(digits=3):
    """Three-digit arithmetic on a small pivot.

    The system, written with three significant digits, is
        1.00e-4 x + 1.00 y = 1.00
        1.00 x + 1.00 y = 2.00
    The true solution is near (1, 1). Chopped arithmetic without a row
    exchange loses the first unknown. Partial pivoting keeps it.
    Each number is (mantissa, exponent) with value = mantissa * 10 ** exponent.
    """
    eps = (100, -6)   # 1.00e-4
    one = (100, -2)   # 1.00
    two = (200, -2)   # 2.00
    rows = [[eps, one, one], [one, one, two]]

    def run(pivoting):
        aug = [[pair for pair in row] for row in rows]
        n = 2
        for k in range(n):
            if pivoting:
                pivot = k
                for i in range(k + 1, n):
                    if abs(aug[i][k][0] * 10 ** aug[i][k][1]) > abs(aug[pivot][k][0] * 10 ** aug[pivot][k][1]):
                        pivot = i
                if pivot != k:
                    aug[k], aug[pivot] = aug[pivot], aug[k]
            for i in range(k + 1, n):
                factor = _chop_div(aug[i][k], aug[k][k], digits)
                for j in range(k, n + 1):
                    aug[i][j] = _chop_sub(aug[i][j], _chop_mul(factor, aug[k][j], digits), digits)
        solution = [(0, 0)] * n
        for i in range(n - 1, -1, -1):
            total = aug[i][n]
            for j in range(i + 1, n):
                total = _chop_sub(total, _chop_mul(aug[i][j], solution[j], digits), digits)
            solution[i] = _chop_div(total, aug[i][i], digits)
        return [item[0] * (10.0 ** item[1]) for item in solution]

    return run(False), run(True)


def zero_pivot_case():
    """A literal zero on the diagonal. Naive elimination must stop. A swap succeeds."""
    matrix = [[0.0, 1.0], [1.0, 1.0]]
    rhs = [1.0, 2.0]
    failed = 0.0
    try:
        gaussian_solve(matrix, rhs, pivoting=False)
    except SingularSystem:
        failed = 1.0
    solved = gaussian_solve(matrix, rhs, pivoting=True)
    return failed, solved


def snapshot():
    """Numbers the browser twin must match. All of them are calculated here."""
    ab, ba = noncommuting_pair()
    _full2, reduced2, load2, displacements2 = classroom_chain(2)
    _full3, reduced3, load3, displacements3 = classroom_chain(3)
    lower, upper, pivots, _swaps = lu_factor(reduced2)
    rebuilt = matmul(permutation_matrix(pivots), reduced2)
    factors = matmul(lower, upper)
    rebuild_gap = 0.0
    for i in range(2):
        for j in range(2):
            rebuild_gap = max(rebuild_gap, abs(rebuilt[i][j] - factors[i][j]))
    mild, harmless = ill_conditioned_pair()
    resid_norm, solution_error = forward_error_example()
    design, observations = line_fit_data()
    fit = least_squares_normal(design, observations)
    fit_qr = least_squares_qr(design, observations)
    fit_svd = least_squares_svd(design, observations)
    eigen_matrix = [[2.0, 1.0], [1.0, 2.0]]
    eigen_large, eigen_small = symmetric_eigenvalues(eigen_matrix)
    rayleigh, _vector = power_iteration(eigen_matrix, [1.0, 0.0], 12)
    _k, _m, _values, omegas, ratios = modal_pair()
    naive, pivoted = chopped_elimination()
    zero_failed, zero_solved = zero_pivot_case()
    jac_x, jac_steps, jac_r = jacobi(reduced2, load2)
    gs_x, gs_steps, gs_r = gauss_seidel(reduced2, load2)
    cg_x, cg_steps, cg_r = conjugate_gradient(reduced2, load2)
    triples = coo_entries(reduced3)
    values, columns, pointers = csr_from_coo(triples, 3)
    sparse_gap = norm2(
        [
            sparse_matvec(values, columns, pointers, displacements3[1:])[i] - load3[i]
            for i in range(3)
        ]
    )
    singular = assemble_chain([STIFFNESS_N_PER_M, STIFFNESS_N_PER_M])
    left_reaction, right_reaction = beam_reactions()
    support = reaction_at_fixed_left(_full2, displacements2)
    scaled = jacobi_preconditioned_symmetric(reduced2)
    q, r = gram_schmidt(design)
    qtq = matmul(transpose(q), q)
    orthogonality = max(abs(qtq[0][1]), abs(qtq[1][0]), abs(qtq[0][0] - 1.0), abs(qtq[1][1] - 1.0))
    u, sigmas, _v = svd_thin([[1.0, 1.0], [2.0, 2.0]])
    return {
        "reaction_left_kN": left_reaction,
        "reaction_right_kN": right_reaction,
        "product_ab_00": ab[0][0],
        "product_ba_00": ba[0][0],
        "dot_example": dot([1.0, 2.0, 3.0], [1.0, 2.0, 2.0]),
        "two_u1": displacements2[1],
        "two_u2": displacements2[2],
        "three_u3": displacements3[3],
        "det_two": determinant(reduced2),
        "det_singular": determinant(singular),
        "rank_singular": float(rank(singular)),
        "cond1_two": condition_1(reduced2),
        "cond2_two": condition_2_symmetric(reduced2),
        "cond1_ill": condition_1(mild),
        "cond1_identity": condition_1(harmless),
        "cond2_preconditioned": condition_2_symmetric(scaled),
        "resid_norm": resid_norm,
        "forward_error": solution_error,
        "ls_intercept": fit[0],
        "ls_slope": fit[1],
        "ls_qr_gap": abs(fit[0] - fit_qr[0]) + abs(fit[1] - fit_qr[1]),
        "ls_svd_gap": abs(fit[0] - fit_svd[0]) + abs(fit[1] - fit_svd[1]),
        "eigen_large": eigen_large,
        "eigen_small": eigen_small,
        "power_rayleigh": rayleigh,
        "omega_high": omegas[0],
        "omega_low": omegas[1],
        "mode_ratio_low": ratios[1],
        "lu_u22": upper[1][1],
        "lu_gap": rebuild_gap,
        "chop_naive_x0": naive[0],
        "chop_pivoted_x0": pivoted[0],
        "chop_naive_x1": naive[1],
        "chop_pivoted_x1": pivoted[1],
        "zero_pivot_failed": zero_failed,
        "zero_pivot_x0": zero_solved[0],
        "zero_pivot_x1": zero_solved[1],
        "jacobi_steps": float(jac_steps),
        "jacobi_u2": jac_x[1],
        "gs_steps": float(gs_steps),
        "gs_u1": gs_x[0],
        "cg_steps": float(cg_steps),
        "cg_residual": cg_r,
        "sparse_nnz": float(len(triples)),
        "dense_entries": 9.0,
        "sparse_bandwidth": float(bandwidth(reduced3)),
        "sparse_gap": sparse_gap,
        "support_reaction_N": support,
        "chain_residual": norm2(residual(reduced2, displacements2[1:], load2)),
        "float_gap": (0.1 + 0.2) - 0.3,
        "trap_x2": trapezoid(lambda t: t * t, 0.0, 1.0, 2),
        "simpson_x2": simpson(lambda t: t * t, 0.0, 1.0, 2),
        "gl2_x4": gauss_legendre(lambda t: t ** 4, 0.0, 1.0, 2),
        "gl3_x4": gauss_legendre(lambda t: t ** 4, 0.0, 1.0, 3),
        "exact_x4": 0.2,
        "qr_orthogonality": orthogonality,
        "svd_sigma_0": sigmas[0],
        "svd_sigma_1": sigmas[1],
        "stored_energy_J": 0.5 * STIFFNESS_N_PER_M * (displacements2[1] ** 2 + (displacements2[2] - displacements2[1]) ** 2),
        "gram_r00": r[0][0],
    }
