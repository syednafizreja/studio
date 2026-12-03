# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Print the locked classroom snapshot as JSON."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import fem

print(json.dumps(fem.snapshot(), sort_keys=True))
