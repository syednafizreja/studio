"""Flat cantilever plate modelled with CalculiX S4 shell elements.

Poisson ratio is 0 so the plate rigidity matches the beam EI = E b t^3 / 12.
A nonzero Poisson ratio would stiffen a wide plate. This is not a plane-stress model.
"""

import sys
from pathlib import Path

COURSES = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(COURSES / "08-structural-simulation" / "python"))

from academy_shell.shell_vtu import corner_normal, write_vtu
from academy_sim.quadmesh import rectangle_quads
from academy_sim.strip import _blocks, _wrapped
from solvers.calculix_run import run_deck

LENGTH_M = 1.0
WIDTH_M = 0.05
THICKNESS_M = 0.01
MODULUS_PA = 200.0e9
POISSON = 0.0
TIP_N = 10.0


def beam_tip_m():
    inertia = WIDTH_M * THICKNESS_M**3 / 12.0
    return TIP_N * LENGTH_M**3 / (3.0 * MODULUS_PA * inertia)


def write_plate(path, nx=10, ny=2):
    raw = rectangle_quads(LENGTH_M, WIDTH_M, nx, ny)
    order = sorted(raw["points"])
    mapping = {tag: index + 1 for index, tag in enumerate(order)}
    points = {mapping[tag]: raw["points"][tag] for tag in order}
    quads = [[mapping[tag] for tag in quad] for quad in raw["quads"]]
    groups = {name: sorted(mapping[tag] for tag in tags) for name, tags in raw["groups"].items() if name != "domain"}
    lines = ["*NODE"]
    for tag in sorted(points):
        x, y = points[tag]
        lines.append(f"{tag}, {x:.10g}, {y:.10g}, 0")
    lines.append("*ELEMENT, TYPE=S4, ELSET=EPLATE")
    for index, quad in enumerate(quads, start=1):
        lines.append(", ".join(str(value) for value in [index, *quad]))
    lines.append("*NSET, NSET=NLEFT")
    lines.extend(_wrapped(groups["left"]))
    lines.append("*NSET, NSET=NRIGHT")
    lines.extend(_wrapped(groups["right"]))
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
    for tag in groups["left"]:
        lines.append(f"{tag}, 1, 6, 0")
    ordered = sorted(groups["right"], key=lambda tag: points[tag][1])
    shares = {tag: 0.0 for tag in ordered}
    for left, right in zip(ordered, ordered[1:]):
        length = abs(points[right][1] - points[left][1])
        share = length / WIDTH_M / 2.0
        shares[left] += share
        shares[right] += share
    lines.extend(["*STEP", "*STATIC", "*CLOAD"])
    for tag, share in shares.items():
        lines.append(f"{tag}, 3, {-TIP_N * share:.10g}")
    lines.extend(["*NODE PRINT, NSET=NALL", "U", "*END STEP", ""])
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    nodes = {tag: (coords[0], coords[1], 0.0) for tag, coords in points.items()}
    if any(corner_normal(nodes, quad)[2] <= 0.0 for quad in quads):
        raise RuntimeError("an S4 quad does not have a +z normal")
    return {
        "points": points,
        "quads": quads,
        "groups": groups,
        "thickness_m": THICKNESS_M,
        "modulus_pa": MODULUS_PA,
        "poisson": POISSON,
        "element": "S4",
    }


def write_plate_vtu(path, model, displacements):
    """Nodal displacement in metres. Coordinates stay on the flat mesh."""
    tags = sorted(model["points"])
    index = {tag: position for position, tag in enumerate(tags)}
    coordinates = [(model["points"][tag][0], model["points"][tag][1], 0.0) for tag in tags]
    cells = [[index[tag] for tag in quad] for quad in model["quads"]]
    values = []
    for tag in tags:
        ux, uy, uz = displacements.get(tag, (0.0, 0.0, 0.0))[:3]
        values.append((ux, uy, uz))
    write_vtu(path, coordinates, cells, {"displacement_m": values})


def tip_displacement(model, dat_text):
    rows = _blocks(dat_text, "displacements")
    values = [rows[tag][-1][2] for tag in model["groups"]["right"]]
    return sum(values) / len(values)
