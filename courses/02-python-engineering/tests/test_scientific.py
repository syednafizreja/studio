# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

import numpy
import pytest

import barbench as b

pytest.importorskip("scipy")
pytest.importorskip("pandas")
matplotlib = pytest.importorskip("matplotlib")
matplotlib.use("Agg")


def test_numpy_stress_matches_the_loop():
    tie = b.worked_tie()
    forces_N = numpy.array(b.LOAD_CASES_KN, dtype=float) * 1000.0
    stress = forces_N / tie["area_m2"] / 1.0e6
    loop = numpy.array(b.stresses_for_load_cases(tie["area_m2"], b.LOAD_CASES_KN), dtype=float)
    assert numpy.allclose(stress, loop, rtol=0.0, atol=1e-9)


def test_brentq_linear_solve_integral_and_interpolation():
    from scipy import linalg, optimize
    from scipy.integrate import quad
    from scipy.interpolate import interp1d

    tie = b.worked_tie()

    def residual(force_n):
        return b.elongation_m(force_n, tie["length_m"], tie["area_m2"], tie["young_pa"]) - 0.0005

    root = optimize.brentq(residual, 0.0, 80_000.0, xtol=1e-10)
    closed = b.force_for_elongation_n(0.0005, tie["length_m"], tie["area_m2"], tie["young_pa"])
    assert root == pytest.approx(closed, abs=1e-6)

    chain = b.two_spring_chain(b.SPRING_K1_N_PER_M, b.SPRING_K2_N_PER_M, b.SPRING_F1_N, b.SPRING_F2_N)
    stiffness = numpy.array([[chain["k11"], chain["k12"]], [chain["k12"], chain["k22"]]], dtype=float)
    solved = linalg.solve(stiffness, numpy.array([b.SPRING_F1_N, b.SPRING_F2_N], dtype=float))
    assert solved[0] == pytest.approx(chain["u1_m"])
    assert solved[1] == pytest.approx(chain["u2_m"])

    work, _estimate = quad(lambda x: b.SPRING_K1_N_PER_M * x, 0.0, chain["u1_m"])
    assert work == pytest.approx(b.spring_work_j(b.SPRING_K1_N_PER_M, chain["u1_m"]))

    curve = interp1d(b.TIE_TABLE_FORCE_KN, b.TIE_TABLE_ELONGATION_MM, kind="linear")
    assert float(curve(25.0)) == pytest.approx(0.375)


def test_pandas_does_not_fill_the_missing_force(tmp_path):
    pandas = pytest.importorskip("pandas")
    frame = pandas.read_csv(b.DATA_BARS)
    assert pandas.isna(frame.loc[frame["name"] == "T6", "force_kN"]).all()
    assert pandas.isna(frame.loc[frame["name"] == "T8", "young_GPa"]).all()
    assert int(frame.loc[frame["name"] == "T7", "width_mm"].iloc[0]) == -20
