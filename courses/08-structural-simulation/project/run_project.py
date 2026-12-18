"""Educational project checks, plus the plane-stress strip when asked.

A missing program is reported. Its result is not invented.
With no arguments the historical summary is printed.

--check prints the analytical strip and whether Gmsh and CalculiX can be imported.
--mesh writes the Gmsh mesh, the CalculiX input, and a model sidecar.
--solve runs CalculiX on that input and does not rebuild it.
--convert writes the VTU from the existing .dat and does not run CalculiX.
--all runs mesh, then solve, then convert.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.snapshot import snapshot
from academy_sim.strip import (
    element_stresses,
    load_model,
    measure,
    mesh,
    reference,
    save_model,
    solve,
    write_inp,
    write_vtu,
)

OUT = Path(__file__).resolve().parent / "out"
INP = OUT / "strip_8.inp"
MODEL = OUT / "strip_8.json"
DAT = OUT / "strip_8.dat"
VTU = OUT / "strip_8.vtu"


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


def _print_measured(got):
    print("extension_m", f"{got['extension_m']:.6e}")
    print("contraction_m", f"{got['contraction_m']:.6e}")
    print("reaction_n", f"{got['reaction_n']:.6e}")
    print("stress_xx_pa", f"{got['stress_xx_pa']:.6e}")
    print("source", "CalculiX CPS4. Not a browser model.")


def cmd_check():
    values = reference()
    print("extension_m", values["extension_m"])
    print("contraction_m", values["contraction_m"])
    print("resultant_n", values["resultant_n"])
    print("stress_xx_pa", values["stress_xx_pa"])
    try:
        import gmsh
    except ImportError:
        print("Gmsh is not installed. The mesh was not built.")
    else:
        print("gmsh", gmsh.__version__)
    from solvers.calculix_run import find_ccx

    program = find_ccx()
    if program is None:
        print("CalculiX ccx was not found. The strip was not solved.")
    else:
        print("calculix", program)
    return 0


def cmd_mesh():
    sample = mesh(8, 4, OUT / "strip_8.msh")
    model = write_inp(sample, INP)
    save_model(MODEL, model)
    print("quads", len(model["quads"]))
    print("inp", INP.name)
    return 0


def cmd_solve():
    if not INP.is_file() or not MODEL.is_file():
        print("The strip input is missing. Run --mesh before --solve.")
        return 2
    try:
        solved = solve(INP)
    except FileNotFoundError as exc:
        print(exc)
        return 2
    got = measure(load_model(MODEL), solved["dat"])
    _print_measured(got)
    print("dat", DAT.name)
    return 0


def cmd_convert():
    if not DAT.is_file() or not MODEL.is_file():
        print("The solver table is missing. Run --solve before --convert.")
        return 2
    model = load_model(MODEL)
    dat = DAT.read_text(encoding="utf-8", errors="replace")
    got = measure(model, dat)
    write_vtu(VTU, model, got["displacements"], element_stresses(dat))
    print("vtu", VTU.name)
    print("displacement_scale", 1)
    print("cell_stress", "mean of each element's integration points, pascals")
    return 0


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if not argv:
        legacy()
        return 0
    command = argv[0]
    if command == "--check":
        return cmd_check()
    if command == "--mesh":
        return cmd_mesh()
    if command == "--solve":
        return cmd_solve()
    if command == "--convert":
        return cmd_convert()
    if command == "--all":
        for step in (cmd_mesh, cmd_solve, cmd_convert):
            code = step()
            if code != 0:
                return code
        return 0
    print("Use no arguments, or --check, --mesh, --solve, --convert, --all.")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
