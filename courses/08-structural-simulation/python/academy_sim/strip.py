"""Plane-stress tension strip. The numbers below are the reference, not a solver dump.

Length 1 m, height 0.2 m, thickness 0.01 m.
Modulus 200 GPa, Poisson 0.3, tensile traction 100 MPa.
Left edge fixed in x. One node fixed in y. Top and bottom traction free.
"""

from pathlib import Path

from academy_sim.quadmesh import rectangle_quads
from solvers.calculix_run import run_deck

LENGTH_M = 1.0
HEIGHT_M = 0.2
THICKNESS_M = 0.01
MODULUS_PA = 200.0e9
POISSON = 0.3
TRACTION_PA = 100.0e6


def reference():
    strain = TRACTION_PA / MODULUS_PA
    return {
        "axial_strain": strain,
        "extension_m": strain * LENGTH_M,
        "contraction_m": POISSON * strain * HEIGHT_M,
        "resultant_n": TRACTION_PA * HEIGHT_M * THICKNESS_M,
        "stress_xx_pa": TRACTION_PA,
    }


def mesh(nx=8, ny=4, msh_path=None):
    return rectangle_quads(LENGTH_M, HEIGHT_M, nx, ny, msh_path)


def _renumber(mesh):
    order = sorted(mesh["points"])
    mapping = {tag: index + 1 for index, tag in enumerate(order)}
    points = {mapping[tag]: mesh["points"][tag] for tag in order}
    quads = [[mapping[tag] for tag in quad] for quad in mesh["quads"]]
    groups = {name: sorted(mapping[tag] for tag in tags) for name, tags in mesh["groups"].items() if name != "domain"}
    anchor = min(groups["left"], key=lambda tag: (points[tag][1], points[tag][0]))
    return points, quads, groups, anchor


def _edge_forces(points, group):
    ordered = sorted(group, key=lambda tag: points[tag][1])
    forces = {tag: 0.0 for tag in ordered}
    for left, right in zip(ordered, ordered[1:]):
        length = abs(points[right][1] - points[left][1])
        share = TRACTION_PA * THICKNESS_M * length / 2.0
        forces[left] += share
        forces[right] += share
    return forces


def _wrapped(tags, width=16):
    values = [str(tag) for tag in tags]
    return [", ".join(values[start:start + width]) for start in range(0, len(values), width)]


def write_inp(mesh, path):
    points, quads, groups, anchor = _renumber(mesh)
    forces = _edge_forces(points, groups["right"])
    lines = ["*NODE"]
    for tag in sorted(points):
        x, y = points[tag]
        lines.append(f"{tag}, {x:.10g}, {y:.10g}, 0")
    lines.append("*ELEMENT, TYPE=CPS4, ELSET=EDOMAIN")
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
        "*SOLID SECTION, ELSET=EDOMAIN, MATERIAL=STEEL",
        f"{THICKNESS_M}",
        "*BOUNDARY",
    ])
    for tag in groups["left"]:
        lines.append(f"{tag}, 1, 1, 0")
    lines.append(f"{anchor}, 2, 2, 0")
    lines.extend([
        "*STEP",
        "*STATIC",
        "*CLOAD",
    ])
    for tag, force in forces.items():
        lines.append(f"{tag}, 1, {force:.10g}")
    lines.extend([
        "*NODE PRINT, NSET=NALL",
        "U",
        "*NODE PRINT, NSET=NLEFT",
        "RF",
        "*NODE PRINT, NSET=NTOP",
        "U",
        "*NODE PRINT, NSET=NBOTTOM",
        "U",
        "*EL PRINT, ELSET=EDOMAIN",
        "S",
        "*NODE FILE",
        "U",
        "*EL FILE",
        "S",
        "*END STEP",
        "",
    ])
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")
    return {"points": points, "quads": quads, "groups": groups, "anchor": anchor, "forces": forces}


def write_vtu(path, model, displacements):
    """ASCII VTU of the solver displacement. Deformation is not scaled."""
    points = model["points"]
    quads = model["quads"]
    tags = sorted(points)
    coords = []
    disp = []
    for tag in tags:
        x, y = points[tag]
        ux, uy, _uz = displacements.get(tag, (0.0, 0.0, 0.0))
        coords.append(f"{x:.8g} {y:.8g} 0")
        disp.append(f"{ux:.8g} {uy:.8g} 0")
    connectivity = []
    offsets = []
    cursor = 0
    index = {tag: position for position, tag in enumerate(tags)}
    for quad in quads:
        connectivity.append(" ".join(str(index[tag]) for tag in quad))
        cursor += 4
        offsets.append(str(cursor))
    types = " ".join(["9"] * len(quads))
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join([
            '<?xml version="1.0"?>',
            '<VTKFile type="UnstructuredGrid" version="0.1" byte_order="LittleEndian">',
            "<UnstructuredGrid>",
            f'<Piece NumberOfPoints="{len(tags)}" NumberOfCells="{len(quads)}">',
            "<PointData>",
            '<DataArray type="Float64" Name="displacement_m" NumberOfComponents="3" format="ascii">',
            " ".join(disp),
            "</DataArray>",
            "</PointData>",
            "<CellData></CellData>",
            "<Points>",
            '<DataArray type="Float64" NumberOfComponents="3" format="ascii">',
            " ".join(coords),
            "</DataArray>",
            "</Points>",
            "<Cells>",
            '<DataArray type="Int32" Name="connectivity" format="ascii">',
            " ".join(connectivity),
            "</DataArray>",
            '<DataArray type="Int32" Name="offsets" format="ascii">',
            " ".join(offsets),
            "</DataArray>",
            '<DataArray type="UInt8" Name="types" format="ascii">',
            types,
            "</DataArray>",
            "</Cells>",
            "</Piece>",
            "</UnstructuredGrid>",
            "</VTKFile>",
            "",
        ]),
        encoding="utf-8",
    )


def _blocks(dat_text, marker):
    rows = {}
    collecting = False
    for line in dat_text.splitlines():
        lower = line.lower()
        if marker in lower and "for set" in lower:
            collecting = True
            continue
        if not collecting:
            continue
        if not line.strip():
            if rows:
                collecting = False
            continue
        parts = line.split()
        try:
            key = int(float(parts[0]))
        except (ValueError, IndexError):
            collecting = False
            continue
        rows.setdefault(key, []).append(tuple(float(part) for part in parts[1:]))
    return rows


def solve(inp_path):
    completed = run_deck(inp_path)
    log = f"{completed.stdout}\n{completed.stderr}"
    dat_path = Path(inp_path).with_suffix(".dat")
    frd_path = Path(inp_path).with_suffix(".frd")
    if completed.returncode != 0 or not dat_path.is_file():
        raise RuntimeError(f"CalculiX did not finish the strip.\n{log[-2000:]}")
    if "error" in log.lower() and "finished" not in log.lower():
        raise RuntimeError(log[-2000:])
    return {"returncode": completed.returncode, "log": log, "dat": dat_path.read_text(encoding="utf-8", errors="replace"), "frd": frd_path}


def measure(model, dat_text):
    displacement_rows = _blocks(dat_text, "displacements")
    displacements = {node: row[-1][:3] for node, rows in displacement_rows.items() for row in [rows]}
    force_rows = _blocks(dat_text, "forces")
    stresses = _blocks(dat_text, "stresses")
    right = [displacements[tag][0] for tag in model["groups"]["right"]]
    top = [displacements[tag][1] for tag in model["groups"]["top"]]
    bottom = [displacements[tag][1] for tag in model["groups"]["bottom"]]
    reaction = 0.0
    for rows in force_rows.values():
        reaction += rows[-1][0]
    sxx = []
    syy = []
    for rows in stresses.values():
        for row in rows:
            # element lines are integ point, sxx, syy, ...
            sxx.append(row[1])
            syy.append(row[2])
    return {
        "extension_m": sum(right) / len(right),
        "contraction_m": (sum(bottom) / len(bottom)) - (sum(top) / len(top)),
        "reaction_n": reaction,
        "stress_xx_pa": sum(sxx) / len(sxx),
        "stress_yy_pa": sum(syy) / len(syy),
        "displacements": displacements,
    }
