"""Parameter export and a deterministic structural sensitivity set."""

from pathlib import Path

from academy_opt.niti_export import identified_params, sensitivity_cases, write_record
from academy_opt.niti_wire import SYNTHETIC

import sys

COURSE11 = Path(__file__).resolve().parents[2] / "11-computational-materials" / "python"
if str(COURSE11) not in sys.path:
    sys.path.insert(0, str(COURSE11))

from academy_materials.brace_truss import BraceModel, roof_targets  # noqa: E402
from academy_materials.parameters import NiTiParams  # noqa: E402


def test_export_writes_the_fitted_thresholds_not_a_hand_copy(tmp_path: Path):
    params, fit = identified_params()
    model = BraceModel(params=params)
    record = write_record(
        tmp_path / "niti.json",
        tmp_path / "niti.tcl",
        params,
        model=model,
        roofs=roof_targets(120.0, 6),
        provenance=SYNTHETIC,
        fitted=["sigma_Ms", "sigma_Af"],
        fixed=["E", "eps_L", "H_f", "H_r"],
        diagnostics={"train_rmse_MPa": fit["train_rmse_MPa"], "holdout_rmse_MPa": fit["holdout_rmse_MPa"]},
    )
    text = (tmp_path / "niti.tcl").read_text(encoding="utf-8")
    assert f"set niti_sigmaMs {params.sigma_Ms:.16g}" in text
    assert f"set niti_sigmaAf {params.sigma_Af:.16g}" in text
    assert record["provenance"] == SYNTHETIC
    assert abs(params.sigma_Ms - 380.0) < 1e-4
    assert abs(params.sigma_Af - 110.0) < 1e-4
    classroom = NiTiParams()
    assert classroom.sigma_Ms == 380.0


def test_threshold_shift_changes_the_structural_peak_and_is_not_a_probability():
    rows = {row["name"]: row for row in sensitivity_cases()}
    assert rows["identified"]["peak_base_shear_N"] == pytest_approx(rows["classroom"]["peak_base_shear_N"])
    assert abs(rows["sigma_Ms_plus_40"]["peak_base_shear_N"] - rows["classroom"]["peak_base_shear_N"]) > 100.0
    assert "reliability" not in rows["sigma_Ms_plus_40"]["provenance"]
    assert rows["identified"]["provenance"].startswith("Synthetic")


def pytest_approx(value: float):
    import pytest

    return pytest.approx(value, rel=1e-6, abs=1e-4)
