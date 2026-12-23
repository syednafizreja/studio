"""Export fitted NiTi parameters for the OpenSees braced-truss model.

The numbers come from NiTiParams or from the synthetic holdout fit.
They are not typed in by hand. The fit recovers classroom thresholds on
noiseless synthetic data. That is not a coupon calibration.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

COURSE11 = Path(__file__).resolve().parents[3] / "11-computational-materials" / "python"
if str(COURSE11) not in sys.path:
    sys.path.insert(0, str(COURSE11))

from academy_materials.brace_truss import BraceModel, run_cyclic  # noqa: E402
from academy_materials.parameters import NiTiParams  # noqa: E402

from .niti_wire import _with_thresholds, holdout_amplitudes

SYNTHETIC = "Synthetic teaching data, not experimental measurements."


def parameter_values(params: NiTiParams) -> dict[str, float]:
    return {
        "E_MPa": params.E,
        "eps_L": params.eps_L,
        "sigma_Ms_MPa": params.sigma_Ms,
        "sigma_Mf_MPa": params.sigma_Mf,
        "sigma_As_MPa": params.sigma_As,
        "sigma_Af_MPa": params.sigma_Af,
        "H_f_MPa": params.H_f,
        "H_r_MPa": params.H_r,
    }


def identified_params(base: NiTiParams | None = None) -> tuple[NiTiParams, dict[str, float]]:
    base = NiTiParams() if base is None else base
    fit = holdout_amplitudes(base)
    model = _with_thresholds(base, fit["sigma_Ms"], fit["sigma_Af"])
    return model, fit


def write_record(
    path_json: Path,
    path_tcl: Path,
    params: NiTiParams,
    *,
    model: BraceModel,
    roofs: list[float],
    provenance: str,
    fitted: list[str],
    fixed: list[str],
    diagnostics: dict[str, float],
) -> dict:
    record = {
        "schema": "niti-opensees-parameters-v1",
        "units": {"stress": "MPa", "strain": "1", "force": "N", "length": "mm"},
        "parameters": parameter_values(params),
        "fitted": fitted,
        "fixed": fixed,
        "training_protocol": "closed synthetic cycle, amplitude 0.03, scored at 0.045",
        "diagnostics": diagnostics,
        "provenance": provenance,
        "assumptions": [
            "one-dimensional",
            "isothermal",
            "rate-independent",
            "no temperature evolution",
            "no fatigue or cyclic degradation",
        ],
        "geometry_mm": {"width": model.width_mm, "height": model.height_mm},
        "areas_mm2": {"elastic": model.elastic_area_mm2, "brace": model.brace_area_mm2},
        "elastic_E_MPa": model.elastic_E_MPa,
    }
    path_json.parent.mkdir(parents=True, exist_ok=True)
    path_json.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
    values = record["parameters"]
    lines = [
        "# Generated from the NiTi parameter record. Do not edit the numbers by hand.",
        f"# provenance: {provenance}",
        f"set width_mm {model.width_mm:.16g}",
        f"set height_mm {model.height_mm:.16g}",
        f"set elastic_E_MPa {model.elastic_E_MPa:.16g}",
        f"set elastic_area_mm2 {model.elastic_area_mm2:.16g}",
        f"set brace_area_mm2 {model.brace_area_mm2:.16g}",
        f"set niti_E {values['E_MPa']:.16g}",
        f"set niti_epsL {values['eps_L']:.16g}",
        f"set niti_sigmaMs {values['sigma_Ms_MPa']:.16g}",
        f"set niti_sigmaMf {values['sigma_Mf_MPa']:.16g}",
        f"set niti_sigmaAs {values['sigma_As_MPa']:.16g}",
        f"set niti_sigmaAf {values['sigma_Af_MPa']:.16g}",
        f"set niti_Hf {values['H_f_MPa']:.16g}",
        f"set niti_Hr {values['H_r_MPa']:.16g}",
        "set roofs {" + " ".join(f"{value:.16g}" for value in roofs) + "}",
        "",
    ]
    path_tcl.write_text("\n".join(lines), encoding="utf-8")
    return record


def sensitivity_cases(base: NiTiParams | None = None) -> list[dict]:
    """Deterministic threshold shifts. This is not a reliability distribution."""

    base = NiTiParams() if base is None else base
    identified, fit = identified_params(base)
    shifted = _with_thresholds(base, base.sigma_Ms + 40.0, base.sigma_Af)
    cases = [
        ("classroom", base, "classroom defaults"),
        ("identified", identified, SYNTHETIC),
        ("sigma_Ms_plus_40", shifted, "deterministic shift of sigma_Ms by 40 MPa; H_f held"),
    ]
    rows = []
    for name, params, provenance in cases:
        result = run_cyclic(BraceModel(params=params))
        rows.append(
            {
                "name": name,
                "provenance": provenance,
                "sigma_Ms_MPa": params.sigma_Ms,
                "sigma_Af_MPa": params.sigma_Af,
                "peak_base_shear_N": result["peaks"]["abs_base_shear_N"],
                "max_abs_z": result["peaks"]["abs_brace_z"],
                "max_abs_brace_strain": result["peaks"]["abs_brace_strain"],
                "closed_brace_energy_J": result["energy_J"]["brace_material"],
                "closed_structural_energy_J": result["energy_J"]["structural"],
                "fit_train_rmse_MPa": fit["train_rmse_MPa"] if name == "identified" else None,
            }
        )
    return rows
