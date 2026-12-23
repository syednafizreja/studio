"""Run the NiTi braced truss in the Tcl OpenSees interpreter and compare it.

The custom material is not loaded into the OpenSeesPy wheel.
"""

from __future__ import annotations

import csv
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE11 = HERE.parents[1] / "11-computational-materials" / "python"
COURSE12 = HERE.parents[1] / "12-engineering-optimisation" / "python"
sys.path.insert(0, str(COURSE11))
sys.path.insert(0, str(COURSE12))

from academy_materials.brace_truss import BraceModel, roof_targets, run_cyclic  # noqa: E402
from academy_materials.parameters import NiTiParams  # noqa: E402
from academy_opt.niti_export import SYNTHETIC, write_record  # noqa: E402

MODEL = HERE / "niti_brace_model.tcl"


def find_opensees() -> Path:
    override = os.environ.get("OPENSEES")
    candidates = []
    if override:
        candidates.append(Path(override))
    candidates.extend(
        [
            Path(r"E:\opensees-niti-src\build\Release\OpenSees.exe"),
            Path(r"E:\opensees-niti-build\OpenSees.exe"),
            Path(r"E:\opensees-niti-build\OpenSees"),
            Path.home() / "opensees-niti-build" / "OpenSees",
            Path("/usr/local/bin/OpenSees"),
        ]
    )
    which = subprocess.run(["where" if os.name == "nt" else "which", "OpenSees"], capture_output=True, text=True)
    if which.returncode == 0:
        candidates.append(Path(which.stdout.splitlines()[0].strip()))
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("OpenSees Tcl interpreter with NiTiSuperelastic was not found")


def write_driver(path: Path, parameter_file: Path, result_csv: Path) -> None:
    path.write_text(
        "\n".join(
            [
                f"set parameter_file {{{parameter_file.as_posix()}}}",
                f"set result_csv {{{result_csv.as_posix()}}}",
                "source $parameter_file",
                f"source {{{MODEL.as_posix()}}}",
                "",
            ]
        ),
        encoding="utf-8",
    )


def run_case(model: BraceModel, out_dir: Path, label: str) -> dict:
    out_dir.mkdir(parents=True, exist_ok=True)
    roofs = roof_targets(120.0 if model.width_mm == 4000.0 else 100.0, 6)
    parameter_tcl = out_dir / f"{label}-parameters.tcl"
    parameter_json = out_dir / f"{label}-parameters.json"
    write_record(
        parameter_json,
        parameter_tcl,
        model.params,
        model=model,
        roofs=roofs,
        provenance="Classroom NiTiParams passed through the export. Not a measured coupon.",
        fitted=[],
        fixed=["E", "eps_L", "sigma_Ms", "sigma_Mf", "sigma_As", "sigma_Af"],
        diagnostics={},
    )
    result_csv = out_dir / f"{label}-opensees.csv"
    driver = out_dir / f"{label}-driver.tcl"
    write_driver(driver, parameter_tcl, result_csv)
    binary = find_opensees()
    env = os.environ.copy()
    tcl_library = binary.parent / "lib" / "tcl8.6"
    if tcl_library.is_dir() and "TCL_LIBRARY" not in env:
        env["TCL_LIBRARY"] = str(tcl_library)
    completed = subprocess.run(
        [str(binary), str(driver)],
        capture_output=True,
        text=True,
        cwd=str(out_dir),
        env=env,
    )
    if completed.returncode != 0 or not result_csv.is_file():
        raise RuntimeError(completed.stdout + "\n" + completed.stderr)
    with result_csv.open(encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    reference = run_cyclic(model, amplitude_mm=120.0 if model.width_mm == 4000.0 else 100.0, steps_per_leg=6)
    if len(rows) != len(reference["rows"]):
        raise RuntimeError(f"OpenSees wrote {len(rows)} rows and the reference has {len(reference['rows'])}")
    worst = {"roof": 0.0, "shear": 0.0, "stress": 0.0, "strain": 0.0, "z": 0.0, "tangent": 0.0, "force": 0.0}
    for got, expect in zip(rows, reference["rows"]):
        pairs = {
            "roof": (float(got["roof_mm"]), expect["roof_mm"]),
            "shear": (float(got["base_shear_N"]), expect["base_shear_N"]),
            "stress": (float(got["brace_stress_MPa"]), expect["brace_stress_MPa"]),
            "strain": (float(got["brace_strain"]), expect["brace_strain"]),
            "z": (float(got["brace_z"]), expect["brace_z"]),
            "tangent": (float(got["brace_tangent_MPa"]), expect["brace_tangent_MPa"]),
            "force": (float(got["brace_force_N"]), expect["brace_force_N"]),
        }
        for key, (left, right) in pairs.items():
            worst[key] = max(worst[key], abs(left - right))
    return {
        "binary": str(binary),
        "stdout": completed.stdout,
        "stderr": completed.stderr,
        "worst_abs": worst,
        "reference_peaks": reference["peaks"],
        "reference_energy_J": reference["energy_J"],
        "rows": len(rows),
    }


def main() -> int:
    out = HERE / "out" / "niti-brace"
    report = run_case(BraceModel(), out, "classroom")
    print(f"binary {report['binary']}")
    print(f"rows {report['rows']}")
    for key, value in report["worst_abs"].items():
        print(f"worst_{key} {value:.6e}")
    print(f"peak_base_shear_N {report['reference_peaks']['abs_base_shear_N']:.6f}")
    print(f"closed_brace_energy_J {report['reference_energy_J']['brace_material']:.6f}")
    print(SYNTHETIC)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
