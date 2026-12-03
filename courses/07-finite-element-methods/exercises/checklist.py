# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""The six names a model still needs after a mesh exists."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
print(" ".join(fem.checklist()))
print("A node list is only the geometry line of that checklist.")
