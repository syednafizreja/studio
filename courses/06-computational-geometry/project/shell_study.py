# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Rebuild the educational shell from parameters.json."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

def main():
    path = Path(__file__).resolve().parent / "parameters.json"
    params = json.loads(path.read_text(encoding="utf-8"))
    rise = float(params["rise_m"])
    crown = g.shell_crown_curvature(rise, float(params["half_x_m"]), float(params["half_z_m"]))
    print("crown_m", g.shell_height(0.0, 0.0, rise, float(params["half_x_m"]), float(params["half_z_m"])))
    print("k1_per_m", crown["k1"])
    print("k2_per_m", crown["k2"])
    print("K", crown["K"])
    print("H", crown["H"])
    for label, nu, nv in (
        ("coarse", int(params["divisions_x_coarse"]), int(params["divisions_z_coarse"])),
        ("fine", int(params["divisions_x_fine"]), int(params["divisions_z_fine"])),
    ):
        print(label, g.mesh_counts(*g.surface_mesh(nu, nv, rise)))
    print("coarse_gap_m", g.chord_error(2.0 * float(params["half_x_m"]) / int(params["divisions_x_coarse"]), rise))
    print("fine_gap_m", g.chord_error(2.0 * float(params["half_x_m"]) / int(params["divisions_x_fine"]), rise))
    print(params["note"])

if __name__ == "__main__":
    main()
