# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""Optional Gmsh rectangle. A missing import is not a mesh."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from academy_fem.mesh import rectangle, try_gmsh_rectangle

course = Path(__file__).resolve().parents[2]
data = json.loads((course / "data" / "cst_patch.json").read_text(encoding="utf-8"))
structured = rectangle(data["length_m"], data["height_m"], data["columns"], data["rows"])
print("structured nodes", len(structured["nodes"]))
print("structured triangles", len(structured["triangles"]))
print("structured source", structured["source"])
generated = try_gmsh_rectangle(data["length_m"], data["height_m"], 0.05)
if generated is None:
    print("Gmsh did not load. No mesh was generated.")
else:
    print("gmsh nodes", len(generated["nodes"]))
    print("gmsh triangles", len(generated["triangles"]))
    print("gmsh source", generated["source"])
    print("This Gmsh count is not a lesson lock.")
