"""Structured grid. Gmsh is reported, not invented."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.mesh import aspect_ratio, cylinder_patch
nodes, quads = cylinder_patch(4, 4)
print(f"nodes {len(nodes)}")
print(f"quads {len(quads)}")
print(f"aspect {aspect_ratio(4, 4):.6f}")
print(f"crown_z {nodes[0][2]:.6f}")
try:
    import gmsh  # noqa: F401
    print("gmsh imported")
except ImportError:
    print("gmsh: not imported")
if len(nodes) != 25 or len(quads) != 16:
    raise SystemExit("mesh check failed")
