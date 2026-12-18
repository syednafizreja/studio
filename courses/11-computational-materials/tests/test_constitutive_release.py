"""State commit, protocol table, and tangent step study. Not a coupon test."""

import pytest

from academy_materials.commit import advance, origin
from academy_materials.experiments import SYNTHETIC_LABEL, teaching_protocols, validate_protocol
from academy_materials.parameters import NiTiParams
from academy_materials.superelastic import niti_update
from academy_materials.tangents import one_sided_difference, tangent_step_study


def test_a_failed_update_leaves_the_committed_point():
    point = origin()
    with pytest.raises(ValueError):
        niti_update(0.01, 1.1, NiTiParams())
    assert point.z == 0.0
    updated = advance(point, 0.001, NiTiParams())
    assert point.stress_MPa == 0.0
    assert updated.stress_MPa == pytest.approx(40.0)
    assert updated.z == 0.0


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


def test_elastic_tangent_step_study_stays_at_roundoff():
    params = NiTiParams()
    errors = tangent_step_study(0.001, 0.0, params, (1e-4, 1e-5, 1e-6))
    assert max(errors) < 1e-8
    threshold = params.sigma_Ms / params.E
    elastic_side = one_sided_difference(threshold, 0.0, params, 1e-6, -1.0)
    assert elastic_side == pytest.approx(params.E, rel=1e-6)
