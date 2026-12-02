# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Hand values for the teaching chain.

ROUND = 1e-12 is a programming tolerance for identities: a matrix product, an
LU rebuild, a residual of a known solution, and a polynomial rule that is
supposed to be exact. It is far above honest roundoff on these tiny numbers
and far below a modelling allowance. It does not mean "about right".

STOP = 1e-8 is the iterative residual gate used by Jacobi, Gauss-Seidel, and
conjugate gradient. A residual under that gate means the typed equations are
satisfied to that gate. It is not a structural tolerance and not a code check.

Passing this file does not validate the spring chain as a physical model.
"""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la

ROUND = 1e-12
STOP = 1e-8


def test_known_products_and_shapes():
    left, right = la.beam_reactions()
    assert left == pytest.approx(8.0, abs=ROUND)
    assert right == pytest.approx(4.0, abs=ROUND)
    assert la.dot([1.0, 2.0, 3.0], [1.0, 2.0, 2.0]) == 11.0
    ab, ba = la.noncommuting_pair()
    assert ab[0][0] == 2.0 and ba[0][0] == 1.0
    assert la.shape(la.identity(3)) == (3, 3)
    with pytest.raises(ValueError):
        la.shape([[1.0, 2.0], [3.0]])


def test_linear_systems_with_known_solutions():
    full, reduced, load, displacements = la.classroom_chain(2)
    assert displacements[1:] == pytest.approx([0.1, 0.2], abs=ROUND)
    assert la.norm2(la.residual(reduced, displacements[1:], load)) < ROUND
    _full, reduced3, load3, three = la.classroom_chain(3)
    assert three[-1] == pytest.approx(0.3, abs=ROUND)
    assert la.norm2(la.residual(reduced3, three[1:], load3)) < ROUND
    assert la.reaction_at_fixed_left(full, displacements) == pytest.approx(-10.0, abs=ROUND)


def test_singular_systems_are_classified_and_refused_by_elimination():
    free = la.assemble_chain([100.0, 100.0])
    assert la.determinant(free) == pytest.approx(0.0, abs=ROUND)
    assert la.rank(free) == 2
    assert la.classify_system(free, [0.0, 0.0, 10.0]) == "none"
    assert la.classify_system(free, [-10.0, 0.0, 10.0]) == "infinite"
    with pytest.raises(la.SingularSystem):
        la.gaussian_solve(free, [0.0, 0.0, 10.0])


def test_pivoting_and_lu_reconstruction():
    naive, pivoted = la.chopped_elimination()
    assert naive[0] == 0.0 and naive[1] == 1.0
    assert pivoted == pytest.approx([1.0, 1.0], abs=ROUND)
    failed, solved = la.zero_pivot_case()
    assert failed == 1.0
    assert solved == pytest.approx([1.0, 1.0], abs=ROUND)
    _full, reduced, load, displacements = la.classroom_chain(2)
    lower, upper, pivots, _swaps = la.lu_factor(reduced)
    assert upper[1][1] == pytest.approx(50.0, abs=ROUND)
    rebuilt = la.matmul(la.permutation_matrix(pivots), reduced)
    factors = la.matmul(lower, upper)
    gap = max(abs(rebuilt[i][j] - factors[i][j]) for i in range(2) for j in range(2))
    assert gap < ROUND
    assert la.lu_solve(reduced, load) == pytest.approx(displacements[1:], abs=ROUND)
    assert la.determinant(reduced) == pytest.approx(10000.0, abs=1e-8)


def test_condition_residual_and_forward_error():
    _full, reduced, _load, _u = la.classroom_chain(2)
    assert la.condition_1(reduced) == pytest.approx(9.0, abs=1e-9)
    assert la.condition_1(la.identity(2)) == pytest.approx(1.0, abs=ROUND)
    ill, _rhs = la.ill_conditioned_pair()
    assert la.condition_1(ill) == pytest.approx(404.01, rel=1e-6)
    resid, forward = la.forward_error_example()
    assert resid == pytest.approx(1.0 / 1024.0, abs=ROUND)
    assert forward == pytest.approx(math.sqrt(2.0), abs=ROUND)
    assert resid < 1e-3 and forward > 1.0
    gap = (0.1 + 0.2) - 0.3
    assert gap != 0.0
    assert abs(gap) < 1e-15


def test_least_squares_qr_and_svd():
    design, observations = la.line_fit_data()
    fit = la.least_squares_normal(design, observations)
    assert fit[0] == pytest.approx(7.0 / 6.0, abs=ROUND)
    assert fit[1] == pytest.approx(0.5, abs=ROUND)
    by_qr = la.least_squares_qr(design, observations)
    by_svd = la.least_squares_svd(design, observations)
    assert by_qr == pytest.approx(fit, abs=1e-12)
    assert by_svd == pytest.approx(fit, abs=1e-9)
    q, r = la.gram_schmidt(design)
    assert r[0][0] == pytest.approx(math.sqrt(3.0), abs=ROUND)
    _left, sigmas, _right = la.svd_thin([[1.0, 1.0], [2.0, 2.0]])
    assert sigmas[0] == pytest.approx(math.sqrt(10.0), abs=1e-12)
    assert sigmas[1] == pytest.approx(0.0, abs=1e-12)


def test_eigenpairs_and_modal_frequencies():
    matrix = [[2.0, 1.0], [1.0, 2.0]]
    large, small = la.symmetric_eigenvalues(matrix)
    assert large == pytest.approx(3.0, abs=ROUND)
    assert small == pytest.approx(1.0, abs=ROUND)
    for value in (large, small):
        vector = la.eigenvector_symmetric(matrix, value)
        image = la.matvec(matrix, vector)
        gap = la.norm2([image[i] - value * vector[i] for i in range(2)])
        assert gap < ROUND
    rayleigh, _vector = la.power_iteration(matrix, [1.0, 0.0], 12)
    assert rayleigh == pytest.approx(3.0, abs=1e-8)
    _full, reduced, _load, _u = la.classroom_chain(2)
    _reduced, _mass, values, omegas, ratios = la.modal_pair()
    assert omegas[1] == pytest.approx(math.sqrt(50.0 * (3.0 - math.sqrt(5.0))), rel=1e-12)
    low = la.eigenvector_symmetric(reduced, values[1])
    assert low[1] / low[0] == pytest.approx((1.0 + math.sqrt(5.0)) / 2.0, abs=1e-9)
    for value in values:
        vector = la.eigenvector_symmetric(reduced, value)
        image = la.matvec(reduced, vector)
        assert la.norm2([image[i] - value * vector[i] for i in range(2)]) < 1e-9


def test_sparse_matches_dense_and_iterations_converge():
    _full, reduced, load, displacements = la.classroom_chain(3)
    triples = la.coo_entries(reduced)
    assert len(triples) == 7
    assert la.bandwidth(reduced) == 1
    values, columns, pointers = la.csr_from_coo(triples, 3)
    sparse = la.sparse_matvec(values, columns, pointers, displacements[1:])
    dense = la.matvec(reduced, displacements[1:])
    assert sparse == pytest.approx(dense, abs=ROUND)
    _full2, reduced2, load2, _u2 = la.classroom_chain(2)
    _x, jac_steps, jac_error = la.jacobi(reduced2, load2)
    _x, gs_steps, gs_error = la.gauss_seidel(reduced2, load2)
    _x, cg_steps, cg_error = la.conjugate_gradient(reduced2, load2)
    assert (jac_steps, gs_steps, cg_steps) == (60, 31, 2)
    assert jac_error <= STOP and gs_error <= STOP and cg_error <= STOP
    with pytest.raises(ValueError):
        la.conjugate_gradient([[0.0, 1.0], [0.0, 0.0]], [1.0, 1.0])


def test_quadrature_accuracy_and_edge_cases():
    assert la.trapezoid(lambda t: t * t, 0.0, 1.0, 2) == pytest.approx(0.375, abs=ROUND)
    assert la.simpson(lambda t: t * t, 0.0, 1.0, 2) == pytest.approx(1.0 / 3.0, abs=ROUND)
    assert la.gauss_legendre(lambda t: t ** 4, 0.0, 1.0, 3) == pytest.approx(0.2, abs=ROUND)
    assert la.gauss_legendre(lambda t: t ** 4, 0.0, 1.0, 2) == pytest.approx(0.19444444444444445, abs=1e-12)
    with pytest.raises(ValueError):
        la.simpson(lambda t: t, 0.0, 1.0, 3)
    with pytest.raises(ValueError):
        la.gauss_legendre(lambda t: t, 0.0, 1.0, 4)
    with pytest.raises(ValueError):
        la.spring_local(0.0)
    with pytest.raises(ValueError):
        la.classroom_chain(0)
