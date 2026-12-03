"""OpenSees cantilever, printed only when the library imports.

A missing import is not a tip displacement.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from academy_sim.beam import cantilever_tip
from academy_sim.sections import second_moment
from academy_sim.snapshot import BEAM_LOAD_N, E_PA


def main():
    analytical = cantilever_tip(2.0, BEAM_LOAD_N, E_PA, second_moment())
    print("euler_down_m", analytical)
    try:
        from solvers.opensees_models import cantilever
        result = cantilever()
    except ModuleNotFoundError:
        print("OpenSeesPy is not installed. No OpenSees tip was invented.")
        return
    print("opensees_tip_m", result["tip_m"])
    print("element", result["element"])
    print("transformation", result["transformation"])


if __name__ == "__main__":
    main()
