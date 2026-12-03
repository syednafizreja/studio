# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Course 06 exercise. Teaching geometry only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

nodes, triangles = g.surface_mesh(4, 3)
text = g.write_msh(nodes, triangles, "shell")
out = Path(__file__).resolve().parents[1] / "project" / "shell-coarse.msh"
out.write_text(text, encoding="utf-8")
print(g.read_msh_counts(text))
print("wrote", out.name)
print("Units are metres. Up is +y. The writer is the course, not a Gmsh log.")
