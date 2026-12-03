"""Print the analytical snapshot. This file does not run CalculiX."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_shell import snapshot  # noqa: E402


def main():
    json.dump(snapshot(), sys.stdout)
    sys.stdout.write("\n")


if __name__ == "__main__":
    main()
