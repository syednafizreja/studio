"""Simply supported square plate, linear eigenvalue buckling.

The closed form is plate_ncr: N_cr = 4 pi^2 D / a^2 for one half-wave in each
direction. The CalculiX factor multiplies the reference line load written in
the *BUCKLE step. Their product is the critical line load of this perfect
plate. It is not a collapse load and not an experimental capacity.

S4 on the same supports did not approach that value, so the benchmark uses S8R.
"""

import math
import sys
from pathlib import Path

COURSES = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(COURSES / "08-structural-simulation" / "python"))

from academy_shell.mechanics import PLATE_SIDE_M, THICKNESS_M, plate_ncr
from academy_shell.shell_vtu import corner_normal, write_vtu
from academy_sim.quadmesh import rectangle_quads
from academy_sim.strip import _blocks, _wrapped
from solvers.calculix_run import buckle_factors, noteworthy_lines, run_deck

REFERENCE_STRESS_PA = 1.0e6
MODULUS_PA = 200.0e9
POISSON = 0.3


def reference_line_load_n_per_m():
    return REFERENCE_STRESS_PA * THICKNESS_M


def _quadratic(raw):
    points = dict(raw["points"])
    mids = {}
    next_tag = max(points) + 1

    def mid(first, second):
        nonlocal next_tag
        key = tuple(sorted((first, second)))
        if key not in mids:
            x1, y1 = points[first]
            x2, y2 = points[second]
            points[next_tag] = ((x1 + x2) / 2.0, (y1 + y2) / 2.0)
            mids[key] = next_tag
            next_tag += 1
        return mids[key]

    quads = []
    for n1, n2, n3, n4 in raw["quads"]:
        quads.append([n1, n2, n3, n4, mid(n1, n2), mid(n2, n3), mid(n3, n4), mid(n4, n1)])
    groups = {}
    for name, tags in raw["groups"].items():
        if name == "domain":
            continue
        present = set(tags)
        extra = [tag for (first, second), tag in mids.items() if first in present and second in present]
        groups[name] = sorted(set(tags).union(extra))
    return points, quads, groups


def _edge_loads(quads, points, group, traction, thickness):
    """Consistent quadratic edge load. Total force equals traction times area of the edge."""
    selected = set(group)
    loads = {}
    for quad in quads:
        corners = quad[:4]
        mids = quad[4:]
        for index in range(4):
            first = corners[index]
            second = corners[(index + 1) % 4]
            if first not in selected or second not in selected:
                continue
            length = abs(points[second][1] - points[first][1])
            total = traction * thickness * length
            loads[first] = loads.get(first, 0.0) + total / 6.0
            loads[mids[index]] = loads.get(mids[index], 0.0) + 2.0 * total / 3.0
            loads[second] = loads.get(second, 0.0) + total / 6.0
    return loads


def write_buckle_plate(path, nx):
    raw = rectangle_quads(PLATE_SIDE_M, PLATE_SIDE_M, nx, nx)
    points, quads, groups = _quadratic(raw)
    order = sorted(points)
    mapping = {tag: index + 1 for index, tag in enumerate(order)}
    points = {mapping[tag]: points[tag] for tag in order}
    quads = [[mapping[tag] for tag in quad] for quad in quads]
    groups = {name: sorted(mapping[tag] for tag in tags) for name, tags in groups.items()}
    nodes = {tag: (coords[0], coords[1], 0.0) for tag, coords in points.items()}
    normals = [corner_normal(nodes, quad) for quad in quads]
    if any(normal[2] <= 0.0 for normal in normals):
        raise RuntimeError("an S8R quad is not counterclockwise when viewed from +z")
    lines = [
        "*HEADING",
        "Simply supported square plate, uniaxial compression, S8R",
        "*NODE",
    ]
    for tag in sorted(points):
        x_coord, y_coord = points[tag]
        lines.append(f"{tag}, {x_coord:.10g}, {y_coord:.10g}, 0")
    lines.append("*ELEMENT, TYPE=S8R, ELSET=EPLATE")
    for index, quad in enumerate(quads, start=1):
        lines.append(", ".join(str(value) for value in [index, *quad]))
    for name in ("left", "right", "bottom", "top"):
        lines.append(f"*NSET, NSET=N{name.upper()}")
        lines.extend(_wrapped(groups[name]))
    lines.append("*NSET, NSET=NALL")
    lines.extend(_wrapped(sorted(points)))
    lines.extend([
        "*MATERIAL, NAME=STEEL",
        "*ELASTIC",
        f"{MODULUS_PA:.10g}, {POISSON}",
        "*SHELL SECTION, ELSET=EPLATE, MATERIAL=STEEL",
        f"{THICKNESS_M}",
        "*BOUNDARY",
    ])
    edge = sorted(set(groups["left"] + groups["right"] + groups["bottom"] + groups["top"]))
    for tag in edge:
        lines.append(f"{tag}, 3, 3, 0")
    # The edge x = 0 stays straight and carries the reaction. One node fixes v,
    # which removes the remaining in-plane rigid motion without restraining Poisson
    # expansion along the whole unloaded edge.
    for tag in groups["left"]:
        lines.append(f"{tag}, 1, 1, 0")
    origin = min(points, key=lambda tag: (points[tag][0], points[tag][1]))
    lines.append(f"{origin}, 2, 2, 0")
    loads = _edge_loads(quads, points, groups["right"], REFERENCE_STRESS_PA, THICKNESS_M)
    lines.extend(["*STEP", "*BUCKLE", "4", "*CLOAD"])
    for tag, force in sorted(loads.items()):
        lines.append(f"{tag}, 1, {-force:.10g}")
    lines.extend([
        "*NODE PRINT, NSET=NALL",
        "U",
        "*NODE FILE",
        "U",
        "*END STEP",
        "",
    ])
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    return {
        "points": points,
        "quads": quads,
        "groups": groups,
        "loads_n": loads,
        "reference_force_n": sum(loads.values()),
        "thickness_m": THICKNESS_M,
        "modulus_pa": MODULUS_PA,
        "poisson": POISSON,
        "element": "S8R",
        "nodes": len(points),
        "elements": len(quads),
        "normal_z_min": min(normal[2] for normal in normals),
        "in_plane": "u fixed on x=0; v fixed at one node",
    }


def solve_buckle_plate(path, nx):
    model = write_buckle_plate(path, nx)
    completed = run_deck(path)
    log = f"{completed.stdout}\n{completed.stderr}"
    dat_path = Path(path).with_suffix(".dat")
    frd_path = Path(path).with_suffix(".frd")
    if completed.returncode != 0 or not dat_path.is_file():
        raise RuntimeError(log[-2000:])
    dat_text = dat_path.read_text(encoding="latin1", errors="replace")
    factors = [factor for factor in buckle_factors(dat_text) if math.isfinite(factor)]
    if not factors:
        raise RuntimeError("CalculiX did not print a finite buckling factor")
    factor = factors[0]
    reference = reference_line_load_n_per_m()
    blocks = _displacement_blocks_after_factors(dat_text)
    if not blocks:
        raise RuntimeError("the buckling table has no eigenmode displacement")
    displacements = blocks[0]
    mode = _mode(displacements, model["points"])
    return {
        **model,
        "factor": factor,
        "factors": factors,
        "reference_line_load_n_per_m": reference,
        "critical_line_load_n_per_m": factor * reference,
        "critical_stress_pa": factor * REFERENCE_STRESS_PA,
        "analytical_line_load_n_per_m": plate_ncr(),
        "mode": mode,
        "displacements": displacements,
        "warnings": noteworthy_lines(log),
        "log": log,
        "frd": frd_path,
    }


def _displacement_blocks_after_factors(dat_text):
    """Displacement tables printed after the buckling-factor heading, in order."""
    lines = dat_text.splitlines()
    start = 0
    for index, line in enumerate(lines):
        if "FACTOR" in line.upper() and "BUCKLING" not in line.upper():
            start = index + 1
            break
    blocks = []
    current = None
    seen = False
    for line in lines[start:]:
        lower = line.lower()
        if "displacements" in lower and "for set" in lower:
            if current:
                blocks.append(current)
            current = {}
            seen = False
            continue
        if current is None:
            continue
        if not line.strip():
            if seen:
                blocks.append(current)
                current = None
            continue
        parts = line.split()
        try:
            key = int(float(parts[0]))
            current[key] = tuple(float(part) for part in parts[1:4])
            seen = True
        except (ValueError, IndexError):
            if seen:
                blocks.append(current)
                current = None
    if current:
        blocks.append(current)
    return blocks


def _mode(rows, points):
    best = None
    for tag, (ux, uy, uz) in rows.items():
        if tag not in points:
            continue
        if best is None or abs(uz) > abs(best["uz"]):
            best = {"uz": uz, "ux": ux, "uy": uy, "xy": points[tag], "node": tag}
    if best is None:
        raise RuntimeError("the buckling table has no nodal displacement on the shell nodes")
    return best


def mesh_study(directory, counts=(8, 12, 16, 24)):
    """Same plate, element, supports, and reference load on several meshes.

    A smaller error on a finer mesh is not assumed. The sequence is reported
    as calculated. Closeness to N_cr is not a collapse load.
    """
    directory = Path(directory)
    rows = []
    analytical = plate_ncr()
    for count in counts:
        result = solve_buckle_plate(directory / f"plate_buckle_{count}.inp", count)
        critical = result["critical_line_load_n_per_m"]
        rows.append({
            "nx": count,
            "elements": result["elements"],
            "nodes": result["nodes"],
            "factor": result["factor"],
            "critical_n_per_m": critical,
            "analytical_n_per_m": analytical,
            "relative_error": (critical - analytical) / analytical,
            "mode_xy": result["mode"]["xy"],
            "mode_uz": result["mode"]["uz"],
            "mode_ux": result["mode"]["ux"],
            "mode_uy": result["mode"]["uy"],
            "warnings": result["warnings"],
        })
    return rows


def write_mode_vtu(path, model, displacements):
    """Mode shape in the solver normalisation. The array is not a displacement in metres."""
    tags = sorted(model["points"])
    index = {tag: position for position, tag in enumerate(tags)}
    coordinates = [(model["points"][tag][0], model["points"][tag][1], 0.0) for tag in tags]
    cells = [[index[tag] for tag in quad] for quad in model["quads"]]
    modes = []
    for tag in tags:
        ux, uy, uz = displacements.get(tag, (0.0, 0.0, 0.0))
        modes.append((ux, uy, uz))
    write_vtu(path, coordinates, cells, {"buckling_mode": modes})
