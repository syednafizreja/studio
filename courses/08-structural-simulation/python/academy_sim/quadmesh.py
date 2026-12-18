"""Structured quad mesh from Gmsh, with physical groups kept.

Gmsh writes only entities that belong to a physical group when any physical
group exists, unless Mesh.SaveAll is set. This module defines the surface and
the four edges, then reads those groups back.
"""

from pathlib import Path


def rectangle_quads(length_m, height_m, nx, ny, msh_path=None):
    if nx < 1 or ny < 1:
        raise ValueError("element counts must be positive")
    import gmsh

    gmsh.initialize()
    try:
        gmsh.option.setNumber("General.Terminal", 0)
        gmsh.model.add("rectangle")
        surface = gmsh.model.occ.addRectangle(0.0, 0.0, 0.0, length_m, height_m)
        gmsh.model.occ.synchronize()
        curves = gmsh.model.getBoundary([(2, surface)], oriented=False)
        edges = {}
        for dim, tag in curves:
            x, y, _z = gmsh.model.occ.getCenterOfMass(dim, tag)
            if abs(x) < 1e-9 * max(1.0, length_m):
                edges["left"] = tag
            elif abs(x - length_m) < 1e-9 * max(1.0, length_m):
                edges["right"] = tag
            elif abs(y) < 1e-9 * max(1.0, height_m):
                edges["bottom"] = tag
            elif abs(y - height_m) < 1e-9 * max(1.0, height_m):
                edges["top"] = tag
        missing = {"left", "right", "bottom", "top"} - set(edges)
        if missing:
            raise RuntimeError(f"Gmsh boundary classification missed {sorted(missing)}")
        domain_group = gmsh.model.addPhysicalGroup(2, [surface], name="domain")
        edge_groups = {
            name: gmsh.model.addPhysicalGroup(1, [tag], name=name) for name, tag in edges.items()
        }
        for name, tag in edges.items():
            count = nx + 1 if name in ("bottom", "top") else ny + 1
            gmsh.model.mesh.setTransfiniteCurve(tag, count)
        gmsh.model.mesh.setTransfiniteSurface(surface)
        gmsh.model.mesh.setRecombine(2, surface)
        gmsh.model.mesh.generate(2)
        if msh_path is not None:
            path = Path(msh_path)
            path.parent.mkdir(parents=True, exist_ok=True)
            gmsh.option.setNumber("Mesh.SaveAll", 0)
            gmsh.write(str(path))
        node_tags, coords, _parametric = gmsh.model.mesh.getNodes()
        points = {}
        for index, tag in enumerate(node_tags):
            points[int(tag)] = (float(coords[3 * index]), float(coords[3 * index + 1]))
        _types, _tags, nodes = gmsh.model.mesh.getElements(2, surface)
        quads = []
        flat = nodes[0]
        if len(flat) % 4 != 0:
            raise RuntimeError("the surface mesh is not a set of 4-node quads")
        for start in range(0, len(flat), 4):
            quad = [int(flat[start + offset]) for offset in range(4)]
            _require_counterclockwise(quad, points)
            quads.append(quad)
        groups = {"domain": [domain_group]}
        for name, group in edge_groups.items():
            tags, _coord = gmsh.model.mesh.getNodesForPhysicalGroup(1, group)
            groups[name] = [int(tag) for tag in tags]
        if len(quads) != nx * ny:
            raise RuntimeError(f"expected {nx * ny} quads, Gmsh returned {len(quads)}")
        for name in ("left", "right", "bottom", "top"):
            if len(groups[name]) < 2:
                raise RuntimeError(f"physical group {name} lost its nodes")
        return {"points": points, "quads": quads, "groups": groups}
    finally:
        gmsh.finalize()


def _require_counterclockwise(quad, points):
    area = 0.0
    for index, tag in enumerate(quad):
        x1, y1 = points[tag]
        x2, y2 = points[quad[(index + 1) % 4]]
        area += x1 * y2 - x2 * y1
    if area <= 0.0:
        raise RuntimeError("a quad is not counterclockwise. CalculiX CPS4 and S4 reject that order.")
