"""Module D stays out of the reported sum."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_lca.classroom import snapshot


def main() -> None:
    values = snapshot()
    parts = values["steel_a1a3"] + values["steel_a4"] + values["steel_a5"] + values["steel_b4"] + values["steel_c"]
    assert abs(parts - values["steel_a_to_c"]) < 1e-9
    assert abs(parts + values["steel_d"] - values["steel_if_d_folded"]) < 1e-9
    print(values["steel_a_to_c"], values["steel_d"])


if __name__ == "__main__":
    main()
