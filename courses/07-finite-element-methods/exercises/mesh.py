# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Structured rectangle. Gmsh only if it imports. No invented count."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_fem.mesh import rectangle, try_gmsh_rectangle

mesh = rectangle(2.0, 0.02, 2, 1)
print("structured_nodes", len(mesh["nodes"]))
print("structured_triangles", len(mesh["triangles"]))
print("top_right_id", 1 * 3 + 2)
got = try_gmsh_rectangle(2.0, 0.02, 0.02)
if got is None:
    print("Gmsh did not load in this interpreter. No Gmsh mesh was generated.")
else:
    print("gmsh_nodes", len(got["nodes"]))
    print("This count depends on the Gmsh version. It is not a lesson lock.")
