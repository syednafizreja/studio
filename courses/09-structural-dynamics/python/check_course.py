"""Print the classroom snapshot as JSON. The page does not run this file."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_dyn.snapshot import snapshot


def main():
    json.dump(snapshot(), sys.stdout)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
