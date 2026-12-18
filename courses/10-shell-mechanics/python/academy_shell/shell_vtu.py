"""ASCII VTU for shell meshes. Coordinates are not magnified."""

import math
from pathlib import Path


def _components(values):
    first = values[0]
    if isinstance(first, (int, float)):
        return 1, [f"{float(value):.10g}" for value in values]
    width = len(first)
    flat = []
    for row in values:
        flat.extend(f"{float(component):.10g}" for component in row)
    return width, flat


def write_vtu(path, coordinates, cells, point_data, cell_data=None):
    """coordinates are (x, y, z). cells use 0-based indices. 4 nodes or 8 nodes."""
    if not cells:
        raise ValueError("a VTU needs at least one cell")
    width = len(cells[0])
    if any(len(cell) != width for cell in cells):
        raise ValueError("every cell in one VTU must have the same node count")
    vtk_type = {4: 9, 8: 23}[width]
    connectivity = []
    offsets = []
    cursor = 0
    for cell in cells:
        connectivity.extend(str(index) for index in cell)
        cursor += width
        offsets.append(str(cursor))
    point_blocks = []
    for name, values in point_data.items():
        components, text = _components(values)
        point_blocks.extend([
            f'<DataArray type="Float64" Name="{name}" NumberOfComponents="{components}" format="ascii">',
            " ".join(text),
            "</DataArray>",
        ])
    cell_blocks = []
    for name, values in (cell_data or {}).items():
        components, text = _components(values)
        cell_blocks.extend([
            f'<DataArray type="Float64" Name="{name}" NumberOfComponents="{components}" format="ascii">',
            " ".join(text),
            "</DataArray>",
        ])
    coords = []
    for x_coord, y_coord, z_coord in coordinates:
        coords.append(f"{x_coord:.10g} {y_coord:.10g} {z_coord:.10g}")
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "\n".join([
            '<?xml version="1.0"?>',
            '<VTKFile type="UnstructuredGrid" version="0.1" byte_order="LittleEndian">',
            "<UnstructuredGrid>",
            f'<Piece NumberOfPoints="{len(coordinates)}" NumberOfCells="{len(cells)}">',
            "<PointData>",
            *point_blocks,
            "</PointData>",
            "<CellData>",
            *cell_blocks,
            "</CellData>",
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
            " ".join([str(vtk_type)] * len(cells)),
            "</DataArray>",
            "</Cells>",
            "</Piece>",
            "</UnstructuredGrid>",
            "</VTKFile>",
            "",
        ]),
        encoding="utf-8",
    )


def parse_calculix_mesh(text):
    """Nodes, shell elements, the elastic line, and the shell thickness."""
    nodes = {}
    elements = []
    element_type = None
    mode = None
    elastic = None
    thickness = None
    want_elastic = False
    want_thickness = False
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("**"):
            continue
        if line.startswith("*"):
            upper = line.upper()
            want_elastic = False
            want_thickness = False
            mode = None
            head = upper.split(",", 1)[0].strip()
            if head == "*NODE":
                mode = "node"
            elif upper.startswith("*ELEMENT"):
                mode = "element"
                element_type = upper.split("TYPE=", 1)[1].split(",", 1)[0].strip()
            elif upper.startswith("*ELASTIC"):
                want_elastic = True
            elif upper.startswith("*SHELL SECTION"):
                want_thickness = True
            continue
        if want_elastic:
            elastic = tuple(float(part) for part in line.split(",") if part.strip())
            want_elastic = False
            continue
        if want_thickness:
            thickness = float(line.split(",")[0])
            want_thickness = False
            continue
        if mode == "node":
            parts = [float(part) for part in line.split(",")]
            nodes[int(parts[0])] = (parts[1], parts[2], parts[3] if len(parts) > 3 else 0.0)
        elif mode == "element":
            parts = [int(float(part)) for part in line.split(",") if part.strip()]
            elements.append(parts[1:])
    return {
        "nodes": nodes,
        "elements": elements,
        "element_type": element_type,
        "elastic": elastic,
        "thickness_m": thickness,
    }


def corner_normal(nodes, element):
    """Normal from the two edges that leave the first corner. Sign follows the node order."""
    first, second, _third, fourth = element[:4]
    ax, ay, az = nodes[first]
    bx, by, bz = nodes[second]
    cx, cy, cz = nodes[fourth]
    ux, uy, uz = bx - ax, by - ay, bz - az
    vx, vy, vz = cx - ax, cy - ay, cz - az
    return (
        uy * vz - uz * vy,
        uz * vx - ux * vz,
        ux * vy - uy * vx,
    )


def normals_agree(nodes, elements):
    normals = [corner_normal(nodes, element) for element in elements]
    mean = tuple(sum(normal[axis] for normal in normals) / len(normals) for axis in range(3))
    scale = math.sqrt(sum(component * component for component in mean))
    if scale == 0.0:
        return False, mean
    for normal in normals:
        if sum(left * right for left, right in zip(normal, mean)) <= 0.0:
            return False, mean
    return True, mean
