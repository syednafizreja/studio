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


def _transient_ready(ops):
    """One transient analysis, after nodes, elements, masses, and loads exist.

    Calling constraints() again after analysis() makes OpenSees print
    "can't set handler after analysis is created". This helper is the only
    place these transient models create that analysis object.
    """
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-12, 25, 0)
    ops.algorithm("Linear")
    ops.integrator("Newmark", 0.5, 0.25)
    ops.analysis("Transient")


def _static_ready(ops):
    """One static analysis, after the loads exist."""
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-12, 10, 0)
    ops.algorithm("Linear")
    ops.integrator("LoadControl", 1.0)
    ops.analysis("Static")


def _coincident_dashpot(ops, dashpot, mass_node, coordinate, anchor_node=None, element_tag=None, copy_tag=None):
    """Viscous zeroLength between two nodes at the same coordinate.

    OpenSees warns when a zeroLength element joins nodes that are apart. The
    copy is placed on the mass node. If anchor_node is omitted the copy is fixed,
    which is a dashpot to the ground. Otherwise equalDOF makes the copy follow
    the anchor, so the element sees the storey drift.

    This helper does not create an analysis. The caller configures the handler
    once, after the rest of the model.
    """
    if not dashpot:
        return
    copy = copy_tag if copy_tag is not None else mass_node + 100
    element = element_tag if element_tag is not None else mass_node + 200
    ops.node(copy, coordinate)
    if anchor_node is None:
        ops.fix(copy, 1)
    else:
        ops.equalDOF(anchor_node, copy, 1)
    ops.element("zeroLength", element, copy, mass_node, "-mat", 2, "-dir", 1)


def sdof_history(force_values, dt, displacement=0.0, velocity=0.0, dashpot=0.0):
    """Relative motion of the classroom oscillator. force_values[i] acts at step i.

    Average acceleration: gamma = 1/2, beta = 1/4. A UniformExcitation is not used
    here; the caller puts -m*ag into force_values when the load is ground acceleration.
    """
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STIFFNESS_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    if dashpot:
        ops.uniaxialMaterial("Viscous", 2, dashpot, 1.0)
        _coincident_dashpot(ops, dashpot, mass_node=2, coordinate=1.0)
    ops.mass(2, MASS_KG)
    ops.timeSeries("Path", 1, "-dt", dt, "-values", *force_values)
    ops.pattern("Plain", 1, 1)
    ops.load(2, 1.0)
    _transient_ready(ops)
    if displacement or velocity:
        ops.setNodeDisp(2, 1, displacement, "-commit")
        ops.setNodeVel(2, 1, velocity, "-commit")
    history = [ops.nodeDisp(2, 1)]
    speeds = [ops.nodeVel(2, 1)]
    relative = [ops.nodeAccel(2, 1)]
    for _step in range(len(force_values) - 1):
        status = ops.analyze(1, dt)
        if status != 0:
            raise RuntimeError("OpenSees transient analysis did not complete.")
        history.append(ops.nodeDisp(2, 1))
        speeds.append(ops.nodeVel(2, 1))
        relative.append(ops.nodeAccel(2, 1))
    return {"displacement_m": history, "velocity_m_s": speeds, "relative_accel_m_s2": relative, "dt_s": dt}


def sdof_base_excitation(accel_values, dt, dashpot=0.0):
    """Ground acceleration through UniformExcitation. Nodal displacement is relative to the ground."""
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STIFFNESS_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    if dashpot:
        ops.uniaxialMaterial("Viscous", 2, dashpot, 1.0)
        _coincident_dashpot(ops, dashpot, mass_node=2, coordinate=1.0)
    ops.mass(2, MASS_KG)
    ops.timeSeries("Path", 1, "-dt", dt, "-values", *accel_values, "-factor", 1.0)
    ops.pattern("UniformExcitation", 1, 1, "-accel", 1)
    _transient_ready(ops)
    history = [ops.nodeDisp(2, 1)]
    relative = [ops.nodeAccel(2, 1)]
    for _step in range(len(accel_values) - 1):
        status = ops.analyze(1, dt)
        if status != 0:
            raise RuntimeError("OpenSees base excitation did not complete.")
        history.append(ops.nodeDisp(2, 1))
        relative.append(ops.nodeAccel(2, 1))
    return {"relative_displacement_m": history, "relative_accel_m_s2": relative, "dt_s": dt}


def three_storey_frequencies():
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    for index, coord in enumerate((0.0, 1.0, 2.0, 3.0)):
        ops.node(index + 1, coord)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STOREY_STIFFNESS_N_PER_M)
    for index in range(1, 4):
        ops.element("truss", index, index, index + 1, 1.0, 1)
        ops.mass(index + 1, STOREY_MASS_KG)
    values = ops.eigen("-fullGenLapack", 3)
    return {"omega_rad_s": sorted(value**0.5 for value in values), "storeys": 3}


def three_storey_modes():
    """Eigenvalues paired with eigenvectors before sorting. Not a transient."""
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    for index, coord in enumerate((0.0, 1.0, 2.0, 3.0)):
        ops.node(index + 1, coord)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STOREY_STIFFNESS_N_PER_M)
    for index in range(1, 4):
        ops.element("truss", index, index, index + 1, 1.0, 1)
        ops.mass(index + 1, STOREY_MASS_KG)
    values = ops.eigen("-fullGenLapack", 3)
    modes = []
    for mode in range(1, 4):
        shape = tuple(ops.nodeEigenvector(node, mode, 1) for node in (2, 3, 4))
        modes.append((values[mode - 1] ** 0.5, shape))
    modes.sort(key=lambda item: item[0])
    return modes


def three_storey_base_excitation(accel_values, dt, dashpot=0.0):
    """UniformExcitation of the three-storey shear building. Displacements are relative.

    Node acceleration from OpenSees is relative to the ground. Absolute floor
    acceleration is that value plus the ground acceleration at the same time.
    """
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    for index, coord in enumerate((0.0, 1.0, 2.0, 3.0)):
        ops.node(index + 1, coord)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, STOREY_STIFFNESS_N_PER_M)
    if dashpot:
        ops.uniaxialMaterial("Viscous", 2, dashpot, 1.0)
    coordinates = (0.0, 1.0, 2.0, 3.0)
    for index in range(1, 4):
        ops.element("truss", index, index, index + 1, 1.0, 1)
        ops.mass(index + 1, STOREY_MASS_KG)
        _coincident_dashpot(
            ops,
            dashpot,
            mass_node=index + 1,
            coordinate=coordinates[index],
            anchor_node=index,
            element_tag=30 + index,
            copy_tag=20 + index,
        )
    ops.timeSeries("Path", 1, "-dt", dt, "-values", *accel_values, "-factor", 1.0)
    ops.pattern("UniformExcitation", 1, 1, "-accel", 1)
    _transient_ready(ops)
    displacement = [[], [], []]
    velocity = [[], [], []]
    acceleration = [[], [], []]

    def grab():
        for level, node in enumerate((2, 3, 4)):
            displacement[level].append(ops.nodeDisp(node, 1))
            velocity[level].append(ops.nodeVel(node, 1))
            acceleration[level].append(ops.nodeAccel(node, 1))

    grab()
    for _step in range(len(accel_values) - 1):
        status = ops.analyze(1, dt)
        if status != 0:
            raise RuntimeError("OpenSees three-storey transient did not complete.")
        grab()
    return {
        "relative_displacement_m": displacement,
        "relative_velocity_m_s": velocity,
        "relative_acceleration_m_s2": acceleration,
        "dt_s": dt,
        "floors": 3,
        "source": "OpenSeesPy UniformExcitation",
    }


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
    _static_ready(ops)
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
