"""Educational shell project. Prints the teaching set and does not rerun research."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print("question: how does curvature, membrane force, and a stated imperfection change a teaching shell number?")
print("geometry: parametric cylinder R = 4 m, plus a two-bar arch that is not that cylinder")
print("form_found: no for the cylinder; the tripod and the two-cable joint are separate from the cable net")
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


def _tools():
    root = Path(__file__).resolve().parents[1]
    sys.path.insert(0, str(root / "python"))
    sys.path.insert(0, str(root.parent / "08-structural-simulation" / "python"))
    return root, root / "project" / "out"


def _report_net(out):
    from academy_shell.formfind import free_joint, teaching_cable_net, write_cable_net

    joint = free_joint(2.0, 500.0, -200.0)
    print(f"cable_x_m {joint['x_m']:.6f}")
    print(f"cable_z_m {joint['z_m']:.6f}")
    print(f"cable_residual_n {joint['residual_n']:.3e}")
    print("cable_joint_not_a_shell 1")
    net = teaching_cable_net()
    print(f"cable_net_free_nodes {len(net['free'])}")
    print(f"cable_net_cables {len(net['cables'])}")
    print(f"cable_net_residual_n {net['residual_peak_n']:.3e}")
    for node in net["free"]:
        _x, _y, z_coord = net["coordinates_m"][node]
        print(f"cable_net_z_{node}_m {z_coord:.6f}")
    print("cable_net_not_a_shell 1")
    written = write_cable_net(out, net)
    print(f"cable_net_csv {written['nodes_csv'].name}")
    return net


def check_shells():
    from academy_shell.mechanics import plate_ncr
    from academy_shell.plate import beam_tip_m

    _root, out = _tools()
    out.mkdir(parents=True, exist_ok=True)
    _report_net(out)
    print(f"plate_ncr_n_per_m {plate_ncr():.6f}")
    print(f"beam_tip_m {-beam_tip_m():.6e}")
    from solvers.calculix_run import find_ccx

    program = find_ccx()
    if program is None:
        print("CalculiX ccx was not found. The shell was not run.")
    else:
        print("calculix", program)
    print("The page does not run CalculiX.")
    return 0


def solve_shells(buckle=False):
    import shutil

    from academy_shell.buckle import mesh_study
    from academy_shell.plate import beam_tip_m, tip_displacement, write_plate, write_plate_vtu
    from academy_shell.shell_vtu import normals_agree, parse_calculix_mesh, write_vtu
    from academy_sim.strip import _blocks
    from solvers.calculix_run import find_ccx, noteworthy_lines, run_deck

    root, out = _tools()
    out.mkdir(parents=True, exist_ok=True)
    _report_net(out)
    if find_ccx() is None:
        print("CalculiX ccx was not found. The shell was not run.")
        return 2
    plate = out / "plate.inp"
    model = write_plate(plate, 10, 2)
    ran = run_deck(plate)
    if ran.returncode != 0:
        print(ran.stdout[-500:])
        return 1
    dat = plate.with_suffix(".dat").read_text(encoding="utf-8", errors="replace")
    rows = _blocks(dat, "displacements")
    displacements = {node: row[-1][:3] for node, row in rows.items()}
    write_plate_vtu(out / "plate.vtu", model, displacements)
    uz = tip_displacement(model, dat)
    print(f"plate_tip_m {uz:.6e}")
    print(f"beam_tip_m {-beam_tip_m():.6e}")
    print(f"plate_thickness_m {model['thickness_m']}")
    print(f"plate_element {model['element']}")
    print(f"plate_warnings {len(noteworthy_lines(ran.stdout + ran.stderr))}")
    deck = root / "calculix" / "scordelis_n4.inp"
    copy = out / "scordelis_n4.inp"
    shutil.copyfile(deck, copy)
    roof = run_deck(copy)
    if roof.returncode != 0:
        return 1
    mesh = parse_calculix_mesh(copy.read_text(encoding="utf-8"))
    agree, mean_normal = normals_agree(mesh["nodes"], mesh["elements"])
    roof_rows = _blocks(copy.with_suffix(".dat").read_text(encoding="utf-8", errors="replace"), "displacements")
    tags = sorted(mesh["nodes"])
    index = {tag: position for position, tag in enumerate(tags)}
    coordinates = [mesh["nodes"][tag] for tag in tags]
    cells = [[index[tag] for tag in element] for element in mesh["elements"]]
    values = []
    for tag in tags:
        if tag not in roof_rows:
            raise RuntimeError(f"Scordelis displacement is missing node {tag}")
        values.append(tuple(roof_rows[tag][-1][:3]))
    write_vtu(out / "scordelis_n4.vtu", coordinates, cells, {"displacement_m": values})
    print("scordelis_ran 1")
    print(f"scordelis_thickness_m {mesh['thickness_m']}")
    print(f"scordelis_element {mesh['element_type']}")
    print(f"scordelis_normals_agree {int(agree)}")
    print(f"scordelis_mean_normal {mean_normal[0]:.4e} {mean_normal[1]:.4e} {mean_normal[2]:.4e}")
    print("scordelis_static_is_not_buckling 1")
    print("source CalculiX S4 and S8R. Not a browser shell and not ShellForm.")
    if not buckle:
        return 0
    print("buckle_support u fixed on x=0; v fixed at one node; w fixed on every edge")
    for row in mesh_study(out / "buckle_study"):
        print(f"buckle_nx {row['nx']}")
        print(f"buckle_elements {row['elements']}")
        print(f"buckle_nodes {row['nodes']}")
        print(f"buckle_factor {row['factor']:.6f}")
        print(f"buckle_critical_n_per_m {row['critical_n_per_m']:.6f}")
        print(f"buckle_relative_error {row['relative_error']:.6e}")
        if row["warnings"]:
            print("buckle_warning", row["warnings"][0])
            return 1
    print("buckle_is_not_a_collapse_load 1")
    print("buckle_finer_mesh_is_not_assumed_closer 1")
    return 0


if __name__ == "__main__" and len(sys.argv) > 1:
    if sys.argv[1] == "--check":
        raise SystemExit(check_shells())
    if sys.argv[1] == "--solve":
        raise SystemExit(solve_shells(False))
    if sys.argv[1] == "--all":
        raise SystemExit(solve_shells(True))
    print("Use no arguments, or --check, --solve, --all.")
    raise SystemExit(2)
