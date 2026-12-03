"""Educational project checks, plus solvers when they are installed.

A missing program is reported. Its result is not invented.
"""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.snapshot import snapshot


def main():
    values = snapshot()
    print("part_a_stress_Pa", values["bar_stress_pa"])
    print("part_b_base_shear_N", values["frame_base_shear_n"])
    print("part_b_drift_m", values["frame_drift_m"])
    try:
        from solvers.calculix_run import find_ccx
    except ModuleNotFoundError:
        find_ccx = lambda: None
    program = find_ccx()
    if program is None:
        print("CalculiX ccx was not found. The patch was not run.")
    else:
        print("calculix", program)
    try:
        import openseespy.opensees  # noqa: F401
    except ModuleNotFoundError:
        print("OpenSeesPy is not installed. The frame script was not run.")
    else:
        from solvers.opensees_models import portal
        result = portal()
        print("opensees_drift_m", result["drift_m"])
        print("opensees_base_shear_N", result["base_shear_n"])


if __name__ == "__main__":
    main()
