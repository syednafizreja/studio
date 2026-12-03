# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Structured triangles, plus an optional Gmsh rectangle of the same domain."""


def rectangle(length_m, height_m, columns, rows):
    """Node id = row * (columns + 1) + column. Triangles are anticlockwise.

    columns and rows are the element counts, not the node counts.
    """
    if columns < 1 or rows < 1:
        raise ValueError("The mesh needs at least one element in each direction.")
    nodes = []
    across = columns + 1
    for row in range(rows + 1):
        y_coord = height_m * row / rows
        for column in range(across):
            nodes.append((length_m * column / columns, y_coord))
    triangles = []
    for row in range(rows):
        for column in range(columns):
            bottom_left = row * across + column
            bottom_right = bottom_left + 1
            top_left = bottom_left + across
            top_right = top_left + 1
            triangles.append((bottom_left, bottom_right, top_right))
            triangles.append((bottom_left, top_right, top_left))
    return {"nodes": nodes, "triangles": triangles, "source": "structured"}


def try_gmsh_rectangle(length_m, height_m, size_m):
    """Mesh the same rectangle with Gmsh. Return None when Gmsh does not load.

    The node count is whatever that Gmsh build produces. It is not a lesson lock.
    """
    try:
        import gmsh
    except (ImportError, OSError):
        return None
    gmsh.initialize()
    gmsh.option.setNumber("General.Terminal", 0)
    try:
        gmsh.model.add("course07-rectangle")
        factory = gmsh.model.geo
        factory.addPoint(0.0, 0.0, 0.0, size_m, 1)
        factory.addPoint(length_m, 0.0, 0.0, size_m, 2)
        factory.addPoint(length_m, height_m, 0.0, size_m, 3)
        factory.addPoint(0.0, height_m, 0.0, size_m, 4)
        factory.addLine(1, 2, 1)
        factory.addLine(2, 3, 2)
        factory.addLine(3, 4, 3)
        factory.addLine(4, 1, 4)
        factory.addCurveLoop([1, 2, 3, 4], 1)
        factory.addPlaneSurface([1], 1)
        gmsh.model.addPhysicalGroup(2, [1], 1, "rectangle")
        factory.synchronize()
        gmsh.model.mesh.generate(2)
        tags, coordinates, _parametric = gmsh.model.mesh.getNodes()
        by_tag = {}
        for index, tag in enumerate(tags):
            by_tag[int(tag)] = (coordinates[3 * index], coordinates[3 * index + 1])
        _types, elem_tags, elem_nodes = gmsh.model.mesh.getElements(2)
        if not elem_nodes:
            raise RuntimeError("Gmsh returned no triangles.")
        ordered = sorted(by_tag)
        index_of = {tag: position for position, tag in enumerate(ordered)}
        triangles = []
        block = elem_nodes[0]
        for offset in range(0, len(block), 3):
            triangles.append(tuple(index_of[int(block[offset + step])] for step in range(3)))
        nodes = [by_tag[tag] for tag in ordered]
        return {"nodes": nodes, "triangles": triangles, "source": "gmsh"}
    finally:
        gmsh.finalize()
