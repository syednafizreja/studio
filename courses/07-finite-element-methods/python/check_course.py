# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Print the locked classroom numbers. The page does not run this file."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_fem.verification import snapshot

if __name__ == "__main__":
    print(json.dumps(snapshot(), sort_keys=True))
