"""Educational project checks. This script does not validate an alloy."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_materials.flag import FlagParams, flag_commit, flag_origin
from academy_materials.parameters import NiTiParams
from academy_materials.snapshot import snapshot
from academy_materials.structural_response import imposed_forces
from academy_materials.superelastic import niti_update


def main() -> None:
    values = snapshot()
    if values["newton_iterations"] > 5 or values["newton_residual_abs_MPa"] > 1e-12:
        raise SystemExit("scalar Newton gate")
    if not (0.0 < values["tangent_rel_error"] < 1e-7):
        raise SystemExit("tangent gate")
    if values["increment_dissipation_MJ_per_m3"] >= -0.1:
        raise SystemExit("coarse dissipation should stay negative")
    params = NiTiParams()
    flag = FlagParams()
    material = niti_update(0.072, 0.0, params)
    structural = flag_commit(0.072, flag_origin(flag), flag)
    gap = structural.stress - material[0]
    if abs(gap - 9.7165991902836) > 1e-9:
        raise SystemExit(gap)
    if material[1] != 1.0:
        raise SystemExit(material)
    forces = imposed_forces(0.02)
    if not (forces["elastic_N"] > forces["superelastic_N"] > forces["bilinear_N"] > 0.0):
        raise SystemExit(forces)
    print("educational project checks passed")
    print("label: educational model, not a validated material law")


if __name__ == "__main__":
    main()
