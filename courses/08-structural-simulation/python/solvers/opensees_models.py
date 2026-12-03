"""OpenSeesPy models whose formulation is named in the call.

elasticBeamColumn with a Linear transformation is Euler-Bernoulli.
It is compared with academy_sim.beam, not with a CalculiX B31 deck.
Steel01 is the bilinear material named in data/bilinear.json.
The uniform-excitation series is the teaching half-sine, not a record.
"""

import json
from pathlib import Path

from academy_sim.dynamics import period, teaching_pulse
from academy_sim.material import bilinear_history
from academy_sim.sections import second_moment
from academy_sim.snapshot import (
    BEAM_LOAD_N,
    DEPTH_M,
    E_PA,
    FRAME_HEIGHT_M,
    FRAME_LOAD_N,
    FRAME_SPAN_M,
    MASS_KG,
    PULSE_M_PER_S2,
    PULSE_S,
    SPRING_N_PER_M,
    STEP_FORCE_N,
    WIDTH_M,
)

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"


def load_ops():
    import openseespy.opensees as ops

    return ops


def _static(ops):
    ops.constraints("Plain")
    ops.numberer("RCM")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-12, 20, 0)
    ops.algorithm("Linear")
    ops.integrator("LoadControl", 1.0)
    ops.analysis("Static")
    status = ops.analyze(1)
    if status != 0:
        raise RuntimeError("OpenSees static analysis did not converge. The result was not replaced.")
    ops.reactions()


def kingpost():
    ops = load_ops()
    model = json.loads((DATA / "truss.json").read_text(encoding="utf-8"))
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 2)
    for index, (x_coord, y_coord) in enumerate(model["nodes_m"], start=1):
        ops.node(index, x_coord, y_coord)
    ops.fix(1, 1, 1)
    ops.fix(2, 0, 1)
    ops.uniaxialMaterial("Elastic", 1, model["modulus_pa"])
    for index, (start, stop) in enumerate(model["members"], start=1):
        ops.element("truss", index, start + 1, stop + 1, model["area_m2"], 1)
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(3, 0.0, -model["apex_load_n"])
    _static(ops)
    return {
        "apex_m": ops.nodeDisp(3, 2),
        "left_vertical_n": ops.nodeReaction(1, 2),
        "element": "truss",
        "material": "Elastic",
    }


def cantilever():
    ops = load_ops()
    inertia = second_moment(WIDTH_M, DEPTH_M)
    area = WIDTH_M * DEPTH_M
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    ops.node(1, 0.0, 0.0)
    ops.node(2, 2.0, 0.0)
    ops.fix(1, 1, 1, 1)
    ops.geomTransf("Linear", 1)
    ops.element("elasticBeamColumn", 1, 1, 2, area, E_PA, inertia, 1)
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, 0.0, -BEAM_LOAD_N, 0.0)
    _static(ops)
    return {
        "tip_m": ops.nodeDisp(2, 2),
        "support_n": ops.nodeReaction(1, 2),
        "element": "elasticBeamColumn",
        "transformation": "Linear",
    }


def portal():
    ops = load_ops()
    inertia = second_moment(WIDTH_M, DEPTH_M)
    area = WIDTH_M * DEPTH_M
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    ops.node(1, 0.0, 0.0)
    ops.node(2, 0.0, FRAME_HEIGHT_M)
    ops.node(3, FRAME_SPAN_M, FRAME_HEIGHT_M)
    ops.node(4, FRAME_SPAN_M, 0.0)
    ops.fix(1, 1, 1, 1)
    ops.fix(4, 1, 1, 1)
    ops.geomTransf("Linear", 1)
    ops.element("elasticBeamColumn", 1, 1, 2, area, E_PA, inertia, 1)
    ops.element("elasticBeamColumn", 2, 2, 3, area, E_PA, inertia, 1)
    ops.element("elasticBeamColumn", 3, 4, 3, area, E_PA, inertia, 1)
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, FRAME_LOAD_N, 0.0, 0.0)
    _static(ops)
    return {
        "drift_m": ops.nodeDisp(2, 1),
        "base_shear_n": ops.nodeReaction(1, 1) + ops.nodeReaction(4, 1),
        "element": "elasticBeamColumn",
        "transformation": "Linear",
    }


def steel_cycle():
    ops = load_ops()
    model = json.loads((DATA / "bilinear.json").read_text(encoding="utf-8"))
    strains = model["strains"]
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Steel01", 1, model["yield_pa"], model["modulus_pa"], model["hardening_ratio"])
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, 1.0)
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-10, 25, 0)
    ops.algorithm("Newton")
    ops.analysis("Static")
    stresses = [0.0]
    station = 0.0
    for target in strains[1:]:
        increment = target - station
        pieces = 20
        ops.integrator("DisplacementControl", 2, 1, increment / pieces)
        ops.analysis("Static")
        for _ in range(pieces):
            status = ops.analyze(1)
            if status != 0:
                raise RuntimeError("Steel01 path did not converge. The stress was not invented.")
        station = target
        stresses.append(ops.eleResponse(1, "axialForce")[0])
    reference, _tangent = bilinear_history(strains, model["modulus_pa"], model["yield_pa"], model["hardening_ratio"])
    return {"stress_pa": stresses, "reference_pa": reference, "material": "Steel01"}


def sdof_frequency():
    ops = load_ops()
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, SPRING_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.mass(2, MASS_KG)
    # ARPACK refuses one mode when only one degree of freedom is free.
    values = ops.eigen("-fullGenLapack", 1)
    omega_squared = values[0] if isinstance(values, (list, tuple)) else values
    return {"omega_rad_s": omega_squared**0.5, "period_s": 2.0 * 3.141592653589793 / (omega_squared**0.5)}


def sdof_step():
    ops = load_ops()
    half = period(SPRING_N_PER_M, MASS_KG) / 2.0
    steps = 20
    dt = half / steps
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, SPRING_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.mass(2, MASS_KG)
    ops.timeSeries("Constant", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, STEP_FORCE_N)
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-10, 15, 0)
    ops.algorithm("Linear")
    ops.integrator("Newmark", 0.5, 0.25)
    ops.analysis("Transient")
    status = ops.analyze(steps, dt)
    if status != 0:
        raise RuntimeError("Newmark transient did not complete.")
    return {"displacement_m": ops.nodeDisp(2, 1), "dt_s": dt, "steps": steps, "excitation": "constant force"}


def sdof_pulse():
    ops = load_ops()
    steps = 40
    dt = PULSE_S / steps
    samples = [teaching_pulse(PULSE_M_PER_S2, PULSE_S, step * dt) for step in range(steps + 1)]
    ops.wipe()
    ops.model("basic", "-ndm", 1, "-ndf", 1)
    ops.node(1, 0.0)
    ops.node(2, 1.0)
    ops.fix(1, 1)
    ops.uniaxialMaterial("Elastic", 1, SPRING_N_PER_M)
    ops.element("truss", 1, 1, 2, 1.0, 1)
    ops.mass(2, MASS_KG)
    ops.timeSeries("Path", 1, "-dt", dt, "-values", *samples)
    ops.pattern("UniformExcitation", 1, 1, "-accel", 1)
    ops.constraints("Plain")
    ops.numberer("Plain")
    ops.system("BandGeneral")
    ops.test("NormDispIncr", 1.0e-10, 15, 0)
    ops.algorithm("Linear")
    ops.integrator("Newmark", 0.5, 0.25)
    ops.analysis("Transient")
    status = ops.analyze(steps, dt)
    if status != 0:
        raise RuntimeError("Teaching-pulse transient did not complete.")
    return {
        "displacement_m": ops.nodeDisp(2, 1),
        "dt_s": dt,
        "steps": steps,
        "excitation": "teaching half-sine acceleration",
    }
