"""Masses for the two reference members."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_lca.classroom import snapshot


def main() -> None:
    values = snapshot()
    assert values["steel_mass_kg"] == 7850.0 * 0.0045 * 6.0
    assert values["rc_volume_m3"] == 0.30 * 0.60 * 6.0
    print(values["steel_mass_kg"], values["rc_volume_m3"], values["rc_bar_kg"])


if __name__ == "__main__":
    main()
