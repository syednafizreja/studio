# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Print the locked classroom snapshot as JSON. Standard library only."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import statics

print(json.dumps(statics.snapshot(), sort_keys=True))
