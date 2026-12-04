"""Run the teaching comparison and write its files."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_lca.reporting import write_tables


def main() -> None:
    write_tables()
    print("wrote project/results.json")


if __name__ == "__main__":
    main()
