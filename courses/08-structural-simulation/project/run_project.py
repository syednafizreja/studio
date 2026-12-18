"""Educational project checks, plus the plane-stress strip when asked.

A missing program is reported. Its result is not invented.
With no arguments the historical summary is printed.
--check, --mesh, --solve, --convert and --all drive the Gmsh strip.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.snapshot import snapshot
from academy_sim.strip import measure, mesh, reference, solve, write_inp, write_vtu


def legacy():
    values = snapshot()
    print("part_a_stress_Pa", values["bar_stress_pa"])
    print("part_b_base_shear_N", values["frame_base_shear_n"])
    print("part_b_drift_m", values["frame_drift_m"])
    try:
        from solvers.calculix_run import find_ccx
    except ModuleNotFoundError:
        find_ccx = lambda: None
    program = find_ccx()
    if program is None:
        print("CalculiX ccx was not found. The patch was not run.")
    else:
        print("calculix", program)
    try:
        import openseespy.opensees  # noqa: F401
    except ModuleNotFoundError:
        print("OpenSeesPy is not installed. The frame script was not run.")
    else:
        from solvers.opensees_models import portal
        result = portal()
        print("opensees_drift_m", result["drift_m"])
        print("opensees_base_shear_N", result["base_shear_n"])


def strip_case(nx=8, ny=4):
    out = Path(__file__).resolve().parent / "out"
    model = write_inp(mesh(nx, ny, out / f"strip_{nx}.msh"), out / f"strip_{nx}.inp")
    solved = solve(out / f"strip_{nx}.inp")
    measured = measure(model, solved["dat"])
    write_vtu(out / f"strip_{nx}.vtu", model, measured["displacements"])
    return measured


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        legacy()
        return 0
    command = argv[0]
    if command == "--check":
        values = reference()
        sample = mesh(4, 2)
        print("extension_m", values["extension_m"])
        print("contraction_m", values["contraction_m"])
        print("resultant_n", values["resultant_n"])
        print("quads", len(sample["quads"]))
        print("groups", " ".join(sorted(sample["groups"])))
        return 0
    if command == "--mesh":
        sample = mesh(8, 4, Path(__file__).resolve().parent / "out" / "strip_8.msh")
        print("quads", len(sample["quads"]))
        return 0
    if command in ("--solve", "--convert", "--all"):
        if command != "--solve":
            mesh(8, 4, Path(__file__).resolve().parent / "out" / "strip_8.msh")
        got = strip_case()
        print("extension_m", f"{got['extension_m']:.6e}")
        print("contraction_m", f"{got['contraction_m']:.6e}")
        print("reaction_n", f"{got['reaction_n']:.6e}")
        print("stress_xx_pa", f"{got['stress_xx_pa']:.6e}")
        print("source", "CalculiX CPS4. Not a browser model.")
        return 0
    print("Use no arguments, or --check, --mesh, --solve, --convert, --all.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
