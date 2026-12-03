# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Rebuild the educational shell from parameters.json and write the mesh package."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g


def write_shell_package(folder, params):
    """Write the report and both MSH files. Return the report dictionary."""
    rise = float(params["rise_m"])
    half_x = float(params["half_x_m"])
    half_z = float(params["half_z_m"])
    report = g.shell_report(
        rise,
        half_x,
        half_z,
        int(params["divisions_x_coarse"]),
        int(params["divisions_z_coarse"]),
        int(params["divisions_x_fine"]),
        int(params["divisions_z_fine"]),
    )
    report["units"] = params["units"]
    report["up"] = params["up"]
    report["note"] = params["note"]
    report["limits"] = (
        "Geometry for a later analysis. No material, no load, and no support. "
        "Not a structural result and not a ShellForm model."
    )
    folder = Path(folder)
    (folder / "geometry_report.json").write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    for label, divisions in (
        ("coarse", report["coarse"]["divisions"]),
        ("fine", report["fine"]["divisions"]),
    ):
        nodes, triangles = g.surface_mesh(divisions[0], divisions[1], rise, half_x, half_z)
        (folder / f"shell-{label}.msh").write_text(g.write_msh(nodes, triangles, "shell"), encoding="utf-8")
    return report


def main():
    folder = Path(__file__).resolve().parent
    params = json.loads((folder / "parameters.json").read_text(encoding="utf-8"))
    report = write_shell_package(folder, params)
    print("crown_m", report["crown_m"])
    print("bezier_centre_y_m", report["bezier_centre_m"][1])
    print("k1_per_m", report["k1_per_m"])
    print("k2_per_m", report["k2_per_m"])
    print("K", report["K_per_m2"])
    print("H", report["H_per_m"])
    for label in ("coarse", "fine"):
        block = report[label]
        print(label, "counts", block["counts"])
        print(label, "quality", block["quality"])
        print(label, "chord_gap_m", block["chord_gap_m"])
    print(report["limits"])


if __name__ == "__main__":
    main()
