"""OpenSeesPy models. A missing import is reported by the caller. A failed analysis is not replaced."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from academy_dyn.constants import (
    DIAPHRAGM_FORCE_N,
    DIAPHRAGM_KA_N_PER_M,
    DIAPHRAGM_KB_N_PER_M,
    DIAPHRAGM_KD_N_PER_M,
    FORCE_N,
    MASS_KG,
    STIFFNESS_N_PER_M,
    STOREY_MASS_KG,
    STOREY_STIFFNESS_N_PER_M,
)
from academy_dyn.sdof import natural_period


def load_ops():
    import openseespy.opensees as ops

    return ops


def _transient(ops, steps, dt):
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-10, 15, 0)
    ops.algorithm("Linear")
    ops.integrator("Newmark", 0.5, 0.25)
    ops.analysis("Transient")
    status = ops.analyze(steps, dt)
    if status != 0:
        raise RuntimeError("OpenSees transient analysis did not complete. The displacement was not invented.")
    return status


def sdof_frequency():
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STIFFNESS_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.mass(2, MASS_KG)
    values = ops.eigen("-fullGenLapack", 1)
    omega_squared = values[0] if isinstance(values, (list, tuple)) else values
    omega = omega_squared**0.5
    return {"omega_rad_s": omega, "period_s": 2.0 * 3.141592653589793 / omega, "element": "truss"}


def sdof_step():
    ops = load_ops()
    half = natural_period() / 2.0
    steps = 20
    dt = half / steps
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STIFFNESS_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.mass(2, MASS_KG)
    ops.timeSeries("Constant", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, FORCE_N)
    status = _transient(ops, steps, dt)
    return {"displacement_m": ops.nodeDisp(2, 1), "status": status, "excitation": "constant force"}


def shear_frequencies_opensees():
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    for index, coord in enumerate((0.0, 1.0, 2.0), start=1):
        ops.node(index, coord)
    ops.fix(1, 1)
    ops.mass(2, STOREY_MASS_KG)
    ops.mass(3, STOREY_MASS_KG)
    ops.uniaxialMaterial("Elastic", 1, STOREY_STIFFNESS_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.element("truss", 2, 2, 3, 1.0, 1)
    values = ops.eigen("-fullGenLapack", 2)
    ordered = sorted(value**0.5 for value in values)
    return {"omega_rad_s": ordered, "element": "truss", "idealisation": "shear building"}


def diaphragm_static():
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.node(3, 2.0)
    ops.node(4, 3.0)
    ops.fix(1, 1)
    ops.fix(4, 1)
    ops.uniaxialMaterial("Elastic", 1, DIAPHRAGM_KA_N_PER_M)
    ops.uniaxialMaterial("Elastic", 2, DIAPHRAGM_KD_N_PER_M)
    ops.uniaxialMaterial("Elastic", 3, DIAPHRAGM_KB_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.element("truss", 2, 2, 3, 1.0, 2)
    ops.element("truss", 3, 3, 4, 1.0, 3)
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, DIAPHRAGM_FORCE_N)
    ops.load(3, DIAPHRAGM_FORCE_N)
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-12, 10, 0)
    ops.algorithm("Linear")
    ops.integrator("LoadControl", 1.0)
    ops.analysis("Static")
    status = ops.analyze(1)
    if status != 0:
        raise RuntimeError("OpenSees static diaphragm analysis did not complete.")
    return {"u_a_m": ops.nodeDisp(2, 1), "u_b_m": ops.nodeDisp(3, 1), "status": status, "element": "truss"}


def frame_period():
    """A one-bay frame with free joint rotation. It is not the shear-building formula."""
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    height = 3.0
    span = 4.0
    nodes = {
        1: (0.0, 0.0),
        2: (span, 0.0),
        3: (0.0, height),
        4: (span, height),
        5: (0.0, 2.0 * height),
        6: (span, 2.0 * height),
    }
    for number, (x_coord, y_coord) in nodes.items():
        ops.node(number, x_coord, y_coord)
    ops.fix(1, 1, 1, 1)
    ops.fix(2, 1, 1, 1)
    ops.mass(3, STOREY_MASS_KG, 0.0, 0.0)
    ops.mass(5, STOREY_MASS_KG, 0.0, 0.0)
    ops.geomTransf("Linear", 1)
    area = 0.01
    inertia = 2.0e-4
    modulus = 200.0e9
    columns = ((1, 3), (2, 4), (3, 5), (4, 6))
    beams = ((3, 4), (5, 6))
    for index, (start, stop) in enumerate(columns + beams, start=1):
        ops.element("elasticBeamColumn", index, start, stop, area, modulus, inertia, 1)
    values = ops.eigen("-fullGenLapack", 2)
    omegas = sorted(value**0.5 for value in values)
    return {
        "omega_rad_s": omegas,
        "period_s": [2.0 * 3.141592653589793 / omega for omega in omegas],
        "element": "elasticBeamColumn",
        "transformation": "Linear",
        "idealisation": "joint rotation free",
    }
