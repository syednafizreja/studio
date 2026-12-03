# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Mesh the educational shell in Gmsh from its exact Bezier controls.

The node count depends on the Gmsh version and the mesh size. The check is
the height error against y = h (1 - (x/a)^2) (1 - (z/b)^2). A missing Gmsh
install prints a sentence and does not invent a count.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g


def mesh_shell(gmsh, mesh_size_m=1.0):
    """Return element-node checks for one Gmsh surface mesh. Gmsh must be open."""
    controls = g.shell_bezier_controls()
    gmsh.model.add("educational-shell")
    tags = []
    tag = 1
    for j in range(3):
        for i in range(3):
            x_position, height, z_position = controls[i][j]
            gmsh.model.occ.addPoint(x_position, height, z_position, tag=tag)
            tags.append(tag)
            tag += 1
    surface = gmsh.model.occ.addBezierSurface(tags, 3)
    gmsh.model.occ.synchronize()
    gmsh.model.addPhysicalGroup(2, [surface], name="shell")
    gmsh.option.setNumber("Mesh.MeshSizeMin", mesh_size_m)
    gmsh.option.setNumber("Mesh.MeshSizeMax", mesh_size_m)
    gmsh.model.mesh.generate(2)
    _types, _element_tags, node_blocks = gmsh.model.mesh.getElements(2, surface)
    used = sorted({int(node) for block in node_blocks for node in block})
    if not used:
        raise RuntimeError("Gmsh produced a surface with no triangle nodes.")
    height_error = 0.0
    highest = 0.0
    for node in used:
        coordinates, _parametric, _dim, _tag = gmsh.model.mesh.getNode(node)
        x_position, height, z_position = coordinates
        height_error = max(height_error, abs(height - g.shell_height(x_position, z_position)))
        highest = max(highest, height)
    groups = gmsh.model.getPhysicalGroups(2)
    physical = gmsh.model.getPhysicalName(2, groups[0][1]) if groups else ""
    element_types, element_tags, _nodes = gmsh.model.mesh.getElements(2, surface)
    return {
        "nodes": len(used),
        "triangles": int(len(element_tags[0])) if element_tags else 0,
        "element_type": int(element_types[0]) if element_types else 0,
        "max_height_error_m": height_error,
        "highest_node_m": highest,
        "physical": physical,
    }


def main():
    try:
        import gmsh
    except (ImportError, OSError):
        print("Gmsh did not load in this interpreter. The checked mesh is the structured shell in geometry.py.")
        return
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    try:
        result = mesh_shell(gmsh)
        print("gmsh_nodes", result["nodes"])
        print("gmsh_triangles", result["triangles"])
        print("element_type", result["element_type"])
        print("physical", result["physical"])
        print("max_height_error_m", result["max_height_error_m"])
        print("highest_node_m", result["highest_node_m"])
        print("The node count depends on the Gmsh version and the mesh size. The height error is the check.")
        if "--write" in sys.argv:
            out = Path(__file__).resolve().parents[1] / "project" / "gmsh-shell.msh"
            gmsh.write(str(out))
            print("wrote", out.name)
    finally:
        gmsh.finalize()


if __name__ == "__main__":
    main()
