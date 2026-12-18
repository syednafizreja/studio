"""Educational shell project. Prints the teaching set and does not rerun research."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print("question: how does curvature, membrane force, and a stated imperfection change a teaching shell number?")
print("geometry: parametric cylinder R = 4 m, plus a two-bar arch that is not that cylinder")
print("form_found: no for the cylinder; yes for the tripod and the cable, with residuals printed")
print(f"mean_1_per_m {values['cyl_mean_1_per_m']:.6f}")
print(f"tripod_z_m {values['tripod_z_m']:.6f}")
print(f"tripod_residual_n {values['tripod_residual_n']:.3e}")
print(f"hoop_n_per_m {values['hoop_n_per_m']:.1f}")
print(f"cantilever_tip_m {values['cantilever_tip_m']:.6f}")
print(f"plate_ncr {values['plate_ncr_n_per_m']:.6f}")
print(f"zoelly_pa {values['zoelly_pa']:.6f}")
print(f"arch_peak_n {values['arch_peak_n']:.6f}")
print(f"arch_imperfect_peak_n {values['arch_imperfect_peak_n']:.6f}")
print(f"scordelis_target {values['scordelis_target']:.4f}")
print("solver: not launched by this script")
print("limitation: no experiment, no ShellForm reproduction, no ribs factors")
if values["arch_peak_n"] <= values["arch_imperfect_peak_n"]:
    raise SystemExit("project check failed")


def solve_shells():
    import shutil
    import sys
    from pathlib import Path

    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "python"))
    out = root / "project" / "out"
    out.mkdir(parents=True, exist_ok=True)
    from academy_shell.formfind import free_joint
    from academy_shell.plate import beam_tip_m, tip_displacement, write_plate
    from solvers.calculix_run import find_ccx, run_deck

    joint = free_joint(2.0, 500.0, -200.0)
    print(f"cable_x_m {joint['x_m']:.6f}")
    print(f"cable_z_m {joint['z_m']:.6f}")
    print(f"cable_residual_n {joint['residual_n']:.3e}")
    if find_ccx() is None:
        print("CalculiX ccx was not found. The shell was not run.")
        return 2
    plate = out / "plate.inp"
    model = write_plate(plate, 10, 2)
    ran = run_deck(plate)
    if ran.returncode != 0:
        print(ran.stdout[-500:])
        return 1
    uz = tip_displacement(model, plate.with_suffix(".dat").read_text(encoding="utf-8", errors="replace"))
    print(f"plate_tip_m {uz:.6e}")
    print(f"beam_tip_m {-beam_tip_m():.6e}")
    deck = root / "calculix" / "scordelis_n4.inp"
    copy = out / "scordelis_n4.inp"
    shutil.copyfile(deck, copy)
    roof = run_deck(copy)
    if roof.returncode != 0:
        return 1
    print("scordelis_ran 1")
    print("source CalculiX S4 and S8R. Not a browser shell and not ShellForm.")
    return 0


if __name__ == "__main__" and len(sys.argv) > 1:
    if sys.argv[1] in ("--solve", "--all", "--check"):
        raise SystemExit(solve_shells())
    print("Use no arguments, or --check, --solve, --all.")
    raise SystemExit(2)
