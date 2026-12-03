# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Mesh the teaching rectangle if Gmsh imports. Otherwise say so and stop cleanly."""

def main():
    try:
        import gmsh
    except (ImportError, OSError):
        print("Gmsh did not load in this interpreter. The checked mesh is the structured shell in geometry.py.")
        return
    gmsh.initialize()
    try:
        gmsh.model.add("panel")
        factory = gmsh.model.geo
        factory.addPoint(0, 0, 0, 0.5, 1)
        factory.addPoint(2, 0, 0, 0.5, 2)
        factory.addPoint(2, 1, 0, 0.5, 3)
        factory.addPoint(0, 1, 0, 0.5, 4)
        factory.addLine(1, 2, 1)
        factory.addLine(2, 3, 2)
        factory.addLine(3, 4, 3)
        factory.addLine(4, 1, 4)
        factory.addCurveLoop([1, 2, 3, 4], 1)
        factory.addPlaneSurface([1], 1)
        gmsh.model.addPhysicalGroup(2, [1], 1, "panel")
        factory.synchronize()
        gmsh.model.mesh.generate(2)
        tags, _coords, _params = gmsh.model.mesh.getNodes()
        print("gmsh_nodes", len(tags))
        print("This count depends on the Gmsh version and algorithm. It is not a lesson lock.")
    finally:
        gmsh.finalize()

if __name__ == "__main__":
    main()
