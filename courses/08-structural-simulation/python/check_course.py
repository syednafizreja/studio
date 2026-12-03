"""Print the classroom snapshot. The JavaScript twin must agree."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_sim.snapshot import snapshot


if __name__ == "__main__":
    json.dump(snapshot(), sys.stdout)
    sys.stdout.write("\n")
