"""Compare one kilogram with one member."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_lca.classroom import snapshot


def main() -> None:
    values = snapshot()
    assert values["ranking_reversed"] == 1.0
    print(f"per kg concrete {values['concrete_per_kg']:.6f}")
    print(f"member steel A-to-C {values['steel_a_to_c']:.6f}")


if __name__ == "__main__":
    main()
