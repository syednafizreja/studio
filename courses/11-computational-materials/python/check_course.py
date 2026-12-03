"""Print the classroom snapshot. This file does not import the research repository."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_materials.snapshot import snapshot  # noqa: E402


def main() -> None:
    json.dump(snapshot(), sys.stdout)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
