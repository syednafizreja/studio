"""Force-density equilibrium for cables.

free_joint is one free node on two cables. cable_net is a triangulated net:
fixed boundary nodes, free internal nodes, and a linear system for every
coordinate. A cable net has no bending stiffness. It is not a shell, and a
form-found shape is not a shell analysis.
"""

import csv
import math
from pathlib import Path


def free_joint(length_m, density, load_z):
    if density <= 0 or length_m <= 0:
        raise ValueError("span and force density must be positive")
    # q (x_support - x) summed over the two cables, plus the applied load.
    # Unknowns are the free joint coordinates x and z.
    left = density
    right = density
    matrix = (
        (left + right, 0.0),
        (0.0, left + right),
    )
    rhs = (left * 0.0 + right * length_m, load_z)
    x = rhs[0] / matrix[0][0]
    z = rhs[1] / matrix[1][1]
    residual_x = left * (0.0 - x) + right * (length_m - x)
    residual_z = left * (0.0 - z) + right * (0.0 - z) + load_z
    return {
        "x_m": x,
        "z_m": z,
        "residual_n": math.hypot(residual_x, residual_z),
        "closed_z_m": load_z / (2.0 * density),
        "kind": "two_cable_joint",
    }


def _solve_dense(matrix, rhs):
    """Gaussian elimination. A tiny pivot is a singular force-density matrix."""
    size = len(rhs)
    rows = [list(matrix[row]) + [rhs[row]] for row in range(size)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda row: abs(rows[row][column]))
        if abs(rows[pivot][column]) <= 1e-12:
            raise RuntimeError("the force-density matrix is singular")
        rows[column], rows[pivot] = rows[pivot], rows[column]
        scale = rows[column][column]
        for row in range(column + 1, size):
            factor = rows[row][column] / scale
            for index in range(column, size + 1):
                rows[row][index] -= factor * rows[column][index]
    solution = [0.0] * size
    for row in range(size - 1, -1, -1):
        unknown = rows[row][size]
        for column in range(row + 1, size):
            unknown -= rows[row][column] * solution[column]
        solution[row] = unknown / rows[row][row]
    return solution


def cable_net(nodes, cables, loads, free):
    """Force-density equilibrium of a cable net. Fixed nodes keep their coordinates.

    q is tension divided by length, in N/m, and must be positive. The same matrix
    is solved for x, y, and z. A cable net is not a shell: it has no bending stiffness,
    and the form-found shape is not by itself a shell analysis.
    """
    if not free:
        raise ValueError("the net needs at least one free node")
    known = set(nodes)
    if not free.issubset(known):
        raise ValueError("a free node is missing from the node list")
    adjacency = {node: [] for node in nodes}
    for start, end, density in cables:
        if start not in known or end not in known or start == end:
            raise ValueError("a cable names a missing or repeated node")
        if density <= 0.0:
            raise ValueError("force density must be positive")
        adjacency[start].append((end, density))
        adjacency[end].append((start, density))
    free_list = sorted(free)
    index = {node: position for position, node in enumerate(free_list)}
    matrix = [[0.0 for _column in free_list] for _row in free_list]
    for node in free_list:
        if not adjacency[node]:
            raise RuntimeError("the force-density matrix is singular")
        row = index[node]
        for other, density in adjacency[node]:
            matrix[row][row] += density
            if other in index:
                matrix[row][index[other]] -= density
    coordinates = {node: tuple(nodes[node]) for node in nodes}
    for axis in range(3):
        rhs = []
        for node in free_list:
            load = loads.get(node, (0.0, 0.0, 0.0))[axis]
            for other, density in adjacency[node]:
                if other not in index:
                    load += density * nodes[other][axis]
            rhs.append(load)
        solved = _solve_dense(matrix, rhs)
        for node, value in zip(free_list, solved):
            updated = list(coordinates[node])
            updated[axis] = value
            coordinates[node] = tuple(updated)
    members = []
    for number, (start, end, density) in enumerate(cables, start=1):
        span = tuple(coordinates[end][axis] - coordinates[start][axis] for axis in range(3))
        length = math.sqrt(sum(component * component for component in span))
        if length <= 0.0:
            raise RuntimeError("a cable has zero length after form finding")
        members.append({
            "cable": number,
            "start": start,
            "end": end,
            "force_density_n_per_m": density,
            "length_m": length,
            "tension_n": density * length,
        })
    residuals = {}
    for node in free_list:
        residual = [loads.get(node, (0.0, 0.0, 0.0))[axis] for axis in range(3)]
        for other, density in adjacency[node]:
            for axis in range(3):
                residual[axis] += density * (coordinates[other][axis] - coordinates[node][axis])
        residuals[node] = tuple(residual)
    peak = max(max(abs(component) for component in residual) for residual in residuals.values())
    return {
        "kind": "cable_net",
        "coordinates_m": coordinates,
        "free": free_list,
        "fixed": sorted(known - free),
        "cables": members,
        "residuals_n": residuals,
        "residual_peak_n": peak,
        "not_a_shell": True,
    }


def teaching_cable_net(spacing_m=1.0, density_n_per_m=500.0, load_z_n=-200.0):
    """4 by 4 nodes. The boundary is fixed. Four internal nodes are free.

    Each cell has the two grid edges and one diagonal, so the net is triangulated.
    The downward load is the same on every free node. This is not a shell.
    """
    if spacing_m <= 0.0 or density_n_per_m <= 0.0:
        raise ValueError("spacing and force density must be positive")
    nodes = {}
    free = set()
    for row in range(4):
        for column in range(4):
            node = row * 4 + column
            nodes[node] = (column * spacing_m, row * spacing_m, 0.0)
            if row in (0, 3) or column in (0, 3):
                continue
            free.add(node)
    cables = []
    for row in range(4):
        for column in range(3):
            cables.append((row * 4 + column, row * 4 + column + 1, density_n_per_m))
    for column in range(4):
        for row in range(3):
            cables.append((row * 4 + column, (row + 1) * 4 + column, density_n_per_m))
    for row in range(3):
        for column in range(3):
            cables.append((row * 4 + column, (row + 1) * 4 + column + 1, density_n_per_m))
    loads = {node: (0.0, 0.0, load_z_n) for node in free}
    solved = cable_net(nodes, cables, loads, free)
    solved["initial_coordinates_m"] = nodes
    solved["spacing_m"] = spacing_m
    solved["load_z_n"] = load_z_n
    return solved


def write_cable_net(directory, solved):
    """CSV of the solved net and an SVG of the initial and form-found shapes."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    nodes_path = directory / "cable_net_nodes.csv"
    cables_path = directory / "cable_net_cables.csv"
    with nodes_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["node", "role", "x_m", "y_m", "z_m", "residual_x_n", "residual_y_n", "residual_z_n"])
        free = set(solved["free"])
        for node, (x_coord, y_coord, z_coord) in sorted(solved["coordinates_m"].items()):
            residual = solved["residuals_n"].get(node, (0.0, 0.0, 0.0))
            writer.writerow([
                node,
                "free" if node in free else "fixed",
                f"{x_coord:.8g}",
                f"{y_coord:.8g}",
                f"{z_coord:.8g}",
                f"{residual[0]:.8g}",
                f"{residual[1]:.8g}",
                f"{residual[2]:.8g}",
            ])
    with cables_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(["cable", "start", "end", "length_m", "force_density_n_per_m", "tension_n"])
        for cable in solved["cables"]:
            writer.writerow([
                cable["cable"],
                cable["start"],
                cable["end"],
                f"{cable['length_m']:.8g}",
                f"{cable['force_density_n_per_m']:.8g}",
                f"{cable['tension_n']:.8g}",
            ])
    svg_path = directory / "cable_net.svg"
    svg_path.write_text(_cable_svg(solved), encoding="utf-8")
    return {"nodes_csv": nodes_path, "cables_csv": cables_path, "svg": svg_path}


def _cable_svg(solved):
    initial = solved["initial_coordinates_m"]
    solved_at = solved["coordinates_m"]
    xs = [point[0] for point in list(initial.values()) + list(solved_at.values())]
    ys = [point[1] for point in list(initial.values()) + list(solved_at.values())]
    zs = [point[2] for point in solved_at.values()]
    span = max(max(xs) - min(xs), max(ys) - min(ys), 1.0)
    drop = min(zs)

    def project(point, sag):
        return (40 + 320 * point[0] / span, 40 + 320 * (1.0 - point[1] / span) - 80 * sag)

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 420 420" role="img">',
        "<title>Cable net, initial plan and form-found shape</title>",
        "<desc>Generated by the force-density solution. This picture is not a shell analysis.</desc>",
    ]
    for cable in solved["cables"]:
        x1, y1 = project(initial[cable["start"]], 0.0)
        x2, y2 = project(initial[cable["end"]], 0.0)
        lines.append(f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="#1C1917" stroke-opacity="0.35"/>')
        u1, v1 = project(solved_at[cable["start"]], solved_at[cable["start"]][2] / drop if drop else 0.0)
        u2, v2 = project(solved_at[cable["end"]], solved_at[cable["end"]][2] / drop if drop else 0.0)
        lines.append(f'<line x1="{u1:.2f}" y1="{v1:.2f}" x2="{u2:.2f}" y2="{v2:.2f}" stroke="#0056D2" stroke-width="1.4"/>')
    lines.append("</svg>")
    return "\n".join(lines) + "\n"
