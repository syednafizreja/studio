"""Linear braced truss: equilibrium, tangent, history, and energy. Not a coupon test."""

import math

import pytest

from academy_materials.brace_truss import (
    CONTROL_DOF,
    FREE_DOFS,
    BraceModel,
    ConvergenceError,
    assemble,
    displace_with_cutback,
    elastic_rank,
    member_geometry,
    newton_to_roof,
    reaction_balance,
    roof_targets,
    run_cyclic,
)
from academy_materials.parameters import NiTiParams
from academy_materials.superelastic import forward_tangent_MPa, niti_update, reverse_tangent_MPa


def test_diagonal_projection_uses_the_original_axis():
    model = BraceModel()
    b_row, length, dofs = member_geometry(model, "brace")
    assert length == pytest.approx(5000.0)
    assert b_row == pytest.approx((-0.8, -0.6, 0.8, 0.6))
    assert dofs == (0, 1, 6, 7)
    displacement = [0.0] * 8
    displacement[CONTROL_DOF] = 1.0
    state = assemble(model, displacement, 0.0)
    assert state["members"]["brace"]["strain"] == pytest.approx(0.8 / 5000.0)
    assert elastic_rank(model) > 1.0


def test_assembled_stiffness_is_the_sum_of_member_outer_products():
    model = BraceModel()
    expected = [[0.0 for _ in range(8)] for _ in range(8)]
    for name, modulus, area in (
        ("left", model.elastic_E_MPa, model.elastic_area_mm2),
        ("right", model.elastic_E_MPa, model.elastic_area_mm2),
        ("chord", model.elastic_E_MPa, model.elastic_area_mm2),
        ("brace", model.params.E, model.brace_area_mm2),
    ):
        b_row, length, dofs = member_geometry(model, name)
        scale = area * modulus / length
        for local_i, global_i in enumerate(dofs):
            for local_j, global_j in enumerate(dofs):
                expected[global_i][global_j] += scale * b_row[local_i] * b_row[local_j]
    state = assemble(model, [0.0] * 8, 0.0)
    for row in range(8):
        assert state["stiffness"][row] == pytest.approx(expected[row])


def test_repeated_trials_use_the_committed_fraction():
    params = NiTiParams()
    loaded = niti_update(0.02, 0.0, params)
    from_origin = niti_update(0.012, 0.0, params)
    from_committed = niti_update(0.012, loaded[1], params)
    assert from_committed[1] != pytest.approx(from_origin[1])
    assert from_committed[2] == pytest.approx(reverse_tangent_MPa(params))
    model = BraceModel()
    displacement = [0.0] * 8
    displacement[CONTROL_DOF] = 80.0
    trial = assemble(model, displacement, 0.0)
    repeated = assemble(model, displacement, 0.0)
    assert repeated["members"]["brace"]["z"] == pytest.approx(trial["members"]["brace"]["z"])
    assert repeated["members"]["brace"]["stress_MPa"] == pytest.approx(trial["members"]["brace"]["stress_MPa"])


def test_free_tangent_matches_a_finite_difference_inside_one_branch():
    model = BraceModel()
    displacement = [0.0] * 8
    displacement[CONTROL_DOF] = 80.0
    current, state, _residuals = newton_to_roof(model, displacement, 0.0, 80.0)
    z_committed = 0.0
    base = assemble(model, current, z_committed)
    step = 1e-5
    for column, dof in enumerate(FREE_DOFS):
        bumped = current[:]
        bumped[dof] += step
        trial = assemble(model, bumped, z_committed)
        for row, residual_dof in enumerate(FREE_DOFS):
            numerical = (trial["force"][residual_dof] - base["force"][residual_dof]) / step
            assert base["stiffness"][residual_dof][dof] == pytest.approx(numerical, rel=1e-6, abs=1e-5)


def test_a_failed_step_does_not_commit():
    model = BraceModel()
    displacement = [0.0] * 8
    with pytest.raises(ConvergenceError):
        displace_with_cutback(model, displacement, 0.0, 120.0, max_iterations=0, max_cutbacks=0)
    assert displacement == [0.0] * 8
    updated, _state, _residuals, _cutbacks = displace_with_cutback(model, displacement, 0.0, 20.0)
    assert displacement == [0.0] * 8
    assert updated[CONTROL_DOF] == pytest.approx(20.0)


def test_cycle_is_equilibrated_and_crosses_both_transformations():
    result = run_cyclic()
    params = NiTiParams()
    assert result["saw_forward_tangent"]
    assert result["saw_reverse_tangent"]
    assert result["peaks"]["abs_brace_z"] > 0.05
    assert result["peaks"]["abs_brace_strain"] > params.sigma_Ms / params.E
    assert result["rows"][0]["brace_z"] == 0.0
    for row in result["rows"]:
        assert row["residual_N"] <= 1e-6
        horizontal, vertical = reaction_balance(row["force_N"])
        assert horizontal == pytest.approx(0.0, abs=1e-6)
        assert vertical == pytest.approx(0.0, abs=1e-6)
        assert row["base_shear_N"] + row["support_horizontal_N"] == pytest.approx(0.0, abs=1e-6)
        stress, zed, tangent = niti_update(row["brace_strain"], _previous_z(result, row["step"]), params)
        assert row["brace_stress_MPa"] == pytest.approx(stress, abs=1e-9)
        assert row["brace_z"] == pytest.approx(zed, abs=1e-12)
        assert row["brace_tangent_MPa"] == pytest.approx(tangent, abs=1e-9)
        assert row["brace_force_N"] == pytest.approx(result["areas_mm2"]["brace"] * stress, abs=1e-8)
    forward = forward_tangent_MPa(params)
    reverse = reverse_tangent_MPa(params)
    assert forward == pytest.approx(1133.6032388663969, rel=1e-12)
    assert reverse == pytest.approx(forward)
    roofs = [row["roof_mm"] for row in result["rows"]]
    assert roofs == pytest.approx(roof_targets(120.0, 6))


def test_material_work_is_not_the_same_ledger_as_the_structural_loop():
    result = run_cyclic()
    closed = result["energy_J"]
    peak = result["energy_at_first_peak_J"]
    assert closed["brace_material"] > 0.0
    assert closed["brace_material"] == pytest.approx(result["energy_Nmm"]["brace_material"] / 1000.0)
    assert peak["structural"] == pytest.approx(peak["brace_material"] + peak["elastic_members"], abs=1e-9)
    assert peak["elastic_members"] > 1.0
    assert abs(closed["elastic_members"]) < 1e-6
    assert closed["structural"] == pytest.approx(closed["brace_material"], abs=1e-6)
    assert abs(peak["structural"] - peak["brace_material"]) == pytest.approx(peak["elastic_members"], abs=1e-9)


def test_the_browser_reference_matches_a_fresh_solve():
    import json
    from pathlib import Path

    text = (Path(__file__).resolve().parents[2] / "07-finite-element-methods" / "js" / "niti-reference.js").read_text(encoding="utf-8")
    payload = json.loads(text.split("=", 1)[1].strip().rstrip(";"))
    fresh = run_cyclic()
    assert len(payload["steps"]) == len(fresh["rows"])
    for stored, row in zip(payload["steps"], fresh["rows"]):
        assert stored["base_shear_N"] == pytest.approx(row["base_shear_N"], abs=1e-9)
        assert stored["brace_z"] == pytest.approx(row["brace_z"], abs=1e-12)
        assert stored["brace_stress_MPa"] == pytest.approx(row["brace_stress_MPa"], abs=1e-9)


def test_a_wider_bay_changes_the_brace_length_and_still_balances():
    short = BraceModel(width_mm=5000.0, height_mm=3000.0, brace_area_mm2=150.0)
    length = member_geometry(short, "brace")[1]
    assert length == pytest.approx(math.hypot(5000.0, 3000.0))
    result = run_cyclic(short, amplitude_mm=100.0, steps_per_leg=4)
    assert result["peaks"]["abs_brace_z"] > 0.02
    for row in result["rows"]:
        horizontal, vertical = reaction_balance(row["force_N"])
        assert horizontal == pytest.approx(0.0, abs=1e-5)
        assert vertical == pytest.approx(0.0, abs=1e-5)


def _previous_z(result: dict, step: int) -> float:
    if step == 0:
        return 0.0
    return result["rows"][step - 1]["brace_z"]
