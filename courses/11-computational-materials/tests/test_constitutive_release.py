"""State commit, protocol table, and tangent step study. Not a coupon test."""

import pytest

from academy_materials.commit import advance, origin
from academy_materials.experiments import SYNTHETIC_LABEL, teaching_protocols, validate_protocol
from academy_materials.parameters import NiTiParams
from academy_materials.superelastic import forward_tangent_MPa, niti_update, reverse_tangent_MPa
from academy_materials.tangents import one_sided_difference, tangent_errors, tangent_step_study


def test_a_failed_advance_leaves_the_committed_point():
    point = advance(origin(), 0.02, NiTiParams())
    frozen = (point.strain, point.z, point.stress_MPa, point.tangent_MPa)
    with pytest.raises(ValueError, match="positive"):
        advance(point, 0.021, NiTiParams(E=-40000.0))
    assert (point.strain, point.z, point.stress_MPa, point.tangent_MPa) == frozen
    updated = advance(point, 0.03, NiTiParams())
    assert (point.strain, point.z, point.stress_MPa, point.tangent_MPa) == frozen
    stress, zed, tangent = niti_update(0.03, frozen[1], NiTiParams())
    assert updated.strain == 0.03
    assert updated.z == pytest.approx(zed)
    assert updated.stress_MPa == pytest.approx(stress)
    assert updated.tangent_MPa == pytest.approx(tangent)


def test_invalid_parameters_are_refused():
    params = NiTiParams()
    with pytest.raises(ValueError, match="finite"):
        niti_update(float("nan"), 0.0, params)
    with pytest.raises(ValueError, match="H_f"):
        niti_update(0.01, 0.0, NiTiParams(40000.0, 0.06, 450.0, 380.0, 180.0, 110.0))
    with pytest.raises(ValueError, match="sigma_Ms"):
        niti_update(0.01, 0.0, NiTiParams(40000.0, 0.06, 100.0, 170.0, 180.0, 110.0))


def test_teaching_protocols_are_labelled_and_ordered():
    rows = teaching_protocols()
    assert rows[0]["provenance"] == SYNTHETIC_LABEL
    names = {row["cycle_id"] for row in rows}
    assert names == {"monotonic", "unload", "partial", "two-amplitudes"}
    validate_protocol(rows)
    broken = [dict(row) for row in rows[:2]]
    broken[1]["stress_MPa"] = ""
    with pytest.raises(ValueError, match="missing"):
        validate_protocol(broken)
    copied = [dict(row) for row in rows[:3]]
    copied.append(dict(copied[-1]))
    with pytest.raises(ValueError, match="duplicate"):
        validate_protocol(copied)


def _expect(strain, z_n, formula, params):
    report = tangent_errors(strain, z_n, params, 1e-6)
    assert report["algorithmic_MPa"] == pytest.approx(formula, rel=1e-12, abs=1e-9)
    assert report["absolute_MPa"] < 1e-4
    assert report["relative"] < 1e-6
    study = tangent_step_study(strain, z_n, params, (1e-4, 1e-5, 1e-6))
    assert max(study) < 1e-4


def test_each_smooth_branch_matches_its_algorithmic_tangent():
    params = NiTiParams()
    loaded = niti_update(0.02, 0.0, params)
    negative = niti_update(-0.02, 0.0, params)
    _expect(0.001, 0.0, params.E, params)
    _expect(0.02, 0.0, forward_tangent_MPa(params), params)
    _expect(0.03, loaded[1], forward_tangent_MPa(params), params)
    _expect(0.012, loaded[1], reverse_tangent_MPa(params), params)
    _expect(-0.012, negative[1], reverse_tangent_MPa(params), params)
    finished = niti_update(0.0, loaded[1], params)
    assert finished[1] == pytest.approx(0.0)
    _expect(0.0, loaded[1], params.E, params)
    saturated = niti_update(0.08, 0.0, params)
    assert saturated[1] == pytest.approx(1.0)
    _expect(0.08, 0.0, params.E, params)


def test_elastic_tangent_step_study_stays_at_roundoff():
    params = NiTiParams()
    errors = tangent_step_study(0.001, 0.0, params, (1e-4, 1e-5, 1e-6))
    assert max(errors) < 1e-8
    threshold = params.sigma_Ms / params.E
    elastic_side = one_sided_difference(threshold, 0.0, params, 1e-6, -1.0)
    assert elastic_side == pytest.approx(params.E, rel=1e-6)
