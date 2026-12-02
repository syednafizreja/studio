# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

import math
from pathlib import Path

import pytest

import barbench as b

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture()
def tie():
    return b.worked_tie()


def test_tie_stress_is_31_25_megapascal(tie):
    assert tie["area_mm2"] == pytest.approx(800.0)
    assert tie["stress_mpa"] == pytest.approx(31.25)
    assert tie["strain"] == pytest.approx(1.5625e-4)
    assert tie["elongation_mm"] == pytest.approx(0.375)


@pytest.mark.parametrize(
    ("force_kN", "stress_MPa"),
    [(5.0, 6.25), (25.0, 31.25), (30.0, 37.5)],
)
def test_tie_stress_scales_across_load_cases(force_kN, stress_MPa):
    report = b.bar_report({**b.STEEL_TIE, "force_kN": force_kN})
    assert report["stress_mpa"] == pytest.approx(stress_MPa)


def test_doubling_the_force_doubles_stress_and_elongation(tie):
    doubled = b.bar_report({**b.STEEL_TIE, "force_kN": 50.0})
    assert doubled["stress_mpa"] == pytest.approx(tie["stress_mpa"] * 2.0)
    assert doubled["elongation_mm"] == pytest.approx(tie["elongation_mm"] * 2.0)


def test_zero_area_is_refused_and_not_returned_as_zero():
    with pytest.raises(ValueError, match="not reported as zero"):
        b.axial_stress_pa(25000.0, 0.0)


def test_negative_width_is_refused():
    with pytest.raises(ValueError, match="positive"):
        b.rectangle_area_m2(-20.0, 40.0)


def test_boolean_is_not_a_force():
    with pytest.raises(TypeError):
        b.kn_to_n(True)


def test_mixed_units_are_refused():
    with pytest.raises(ValueError, match="cannot convert"):
        b.convert_unit(25.0, "kN", "mm")


def test_load_cases_match_the_hand_ratio(tie):
    stresses = b.stresses_for_load_cases(tie["area_m2"], b.LOAD_CASES_KN)
    assert stresses[0] == pytest.approx(6.25)
    assert stresses[5] == pytest.approx(37.5)
    assert stresses[4] == pytest.approx(tie["stress_mpa"])


def test_vector_3_4_has_magnitude_5():
    assert b.vector_magnitude((3.0, 4.0)) == pytest.approx(5.0)


def test_spring_chain_matches_equilibrium():
    chain = b.two_spring_chain(b.SPRING_K1_N_PER_M, b.SPRING_K2_N_PER_M, b.SPRING_F1_N, b.SPRING_F2_N)
    assert chain["u1_m"] == pytest.approx(0.008)
    assert chain["u2_m"] == pytest.approx(0.0095)
    residual_1 = chain["k11"] * chain["u1_m"] + chain["k12"] * chain["u2_m"] - b.SPRING_F1_N
    residual_2 = chain["k12"] * chain["u1_m"] + chain["k22"] * chain["u2_m"] - b.SPRING_F2_N
    assert residual_1 == pytest.approx(0.0, abs=1e-9)
    assert residual_2 == pytest.approx(0.0, abs=1e-9)


def test_zero_stiffness_is_not_a_zero_displacement():
    with pytest.raises(ValueError, match="not a solved displacement of zero"):
        b.two_spring_chain(0.0, b.SPRING_K2_N_PER_M, b.SPRING_F1_N, b.SPRING_F2_N)


def test_bisection_matches_the_closed_form(tie):
    found = b.force_root_n(0.0005, tie["length_m"], tie["area_m2"], tie["young_pa"])
    assert found["closed_form_n"] / 1000.0 == pytest.approx(100.0 / 3.0)
    assert found["bisection_n"] == pytest.approx(found["closed_form_n"], rel=1e-8)
    assert found["steps"]


def test_bisection_does_not_pretend_success_without_a_sign_change():
    with pytest.raises(ValueError, match="change sign"):
        b.bisection(lambda x: x * x + 1.0, 0.0, 1.0)


def test_governing_area_is_the_elongation_limit(tie):
    governed = b.governing_area_m2(tie["force_n"], tie["length_m"], tie["young_pa"], 250.0e6, 0.0005)
    assert governed["governed_by"] == "elongation"
    assert governed["area_mm2"] == pytest.approx(600.0)
    assert governed["area_stress_m2"] * 1.0e6 == pytest.approx(100.0)


def test_table_interpolation_at_25_kilonewtons_is_the_tie_elongation():
    assert b.linear_interpolate(b.TIE_TABLE_FORCE_KN, b.TIE_TABLE_ELONGATION_MM, 25.0) == pytest.approx(0.375)


def test_interpolation_does_not_invent_a_point_past_the_table():
    with pytest.raises(ValueError, match="does not extrapolate"):
        b.linear_interpolate(b.TIE_TABLE_FORCE_KN, b.TIE_TABLE_ELONGATION_MM, 40.0)


def test_classroom_table_keeps_missing_and_rejects_a_negative_width():
    study = b.study_rows(b.read_bars_csv())
    assert [item["name"] for item in study["complete"]] == ["T1", "T2", "T3", "T4", "T5"]
    partial = {item["name"]: item for item in study["partial"]}
    assert partial["T6"]["stress_mpa"] is None
    assert "force_kN" in partial["T6"]["missing"]
    assert partial["T8"]["stress_mpa"] == pytest.approx(40_000.0 / 0.015 / 1.0e6)
    assert partial["T8"]["elongation_mm"] is None
    assert study["rejected"][0]["name"] == "T7"
    assert any("-20" in reason or "not -20" in reason for reason in study["rejected"][0]["reasons"])


def test_join_does_not_invent_a_force():
    joined = b.join_materials(b.read_bars_csv(), b.read_materials_csv())
    t6 = next(row for row in joined if row["name"] == "T6")
    assert t6["force_kN"] is None
    assert t6["density_kg_m3"] == pytest.approx(2700.0)


def test_mean_steel_uses_only_complete_rows():
    means = b.mean_stress_by_material(b.study_rows(b.read_bars_csv())["complete"])
    assert means["steel"] == pytest.approx((31.25 + 100.0 + 120.0) / 3.0)
    assert means["aluminium"] == pytest.approx(28.8)


def test_blank_text_is_missing_and_words_are_not_zero():
    assert b.optional_float("  ", "force_kN") is None
    with pytest.raises(ValueError, match="not treated as zero"):
        b.optional_float("missing", "force_kN")


def test_course_format_is_not_bankers_rounding():
    assert round(2.5) == 2
    assert b.format_number(2.5, 0) == "3"


def test_condition_number_is_finite_and_mild():
    value = b.spring_condition_number()
    assert math.isfinite(value)
    assert 1.0 < value < 20.0


def test_result_writer_round_trip(tmp_path, tie):
    destination = tmp_path / "bar_results.csv"
    b.write_result_csv(destination, [tie])
    text = destination.read_text(encoding="utf-8")
    assert "T1" in text
    assert "31.25" in text or "stress_mpa" in text


def test_provenance_file_exists_and_names_the_rows():
    text = (ROOT / "data" / "PROVENANCE.md").read_text(encoding="utf-8")
    assert "not measurements" in text.lower() or "They are not measurements" in text
    assert "T7" in text
    assert "ShellBench" in text
