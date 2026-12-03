"""Bilinear kinematic spring. The state is force and back-force, not a NiTi fraction."""

from academy_dyn.constants import HARDENING, STIFFNESS_N_PER_M, YIELD_FORCE_N


def bilinear_history(displacements, stiffness=STIFFNESS_N_PER_M, yield_force=YIELD_FORCE_N, ratio=HARDENING):
    if ratio < 0.0 or ratio >= 1.0:
        raise ValueError("The hardening ratio must lie in [0, 1).")
    tangent = ratio * stiffness
    hardening = 0.0 if ratio == 0.0 else stiffness * tangent / (stiffness - tangent)
    force = 0.0
    back = 0.0
    previous = displacements[0]
    forces = [0.0]
    for displacement in displacements[1:]:
        trial = force + stiffness * (displacement - previous)
        over = abs(trial - back) - yield_force
        if over <= 0.0:
            force = trial
        else:
            direction = 1.0 if (trial - back) > 0.0 else -1.0
            plastic = over / (stiffness + hardening)
            force = trial - stiffness * plastic * direction
            back += hardening * plastic * direction
        forces.append(force)
        previous = displacement
    return {"force_n": forces, "back_n": back}


def plastic_cycle(peak=0.02, steps=20, ratio=HARDENING):
    """Out and back along one line: 0, peak, 0. Residual force is the value at the return."""
    rising = [peak * index / steps for index in range(steps + 1)]
    falling = [peak * (1.0 - index / steps) for index in range(1, steps + 1)]
    history = bilinear_history(rising + falling, ratio=ratio)
    return {
        "peak_force_n": max(history["force_n"]),
        "residual_force_n": history["force_n"][-1],
        "end_displacement_m": 0.0,
    }


def residual_displacement(peak=0.02, stiffness=STIFFNESS_N_PER_M, yield_force=YIELD_FORCE_N):
    """Elastic-perfectly plastic unload to zero force, from a peak beyond yield."""
    yield_displacement = yield_force / stiffness
    if peak <= yield_displacement:
        return 0.0
    force_at_peak = yield_force
    return peak - force_at_peak / stiffness


def zero_force_displacement(peak=0.02, steps=80):
    samples = [peak * index / steps for index in range(steps + 1)]
    samples.extend(peak * (1.0 - 2.0 * index / steps) for index in range(1, steps + 1))
    history = bilinear_history(samples, ratio=0.0)
    for index in range(1, len(samples)):
        previous = history["force_n"][index - 1]
        force = history["force_n"][index]
        if previous > 0.0 and force <= 0.0:
            span = previous - force
            fraction = 0.0 if span == 0.0 else previous / span
            return samples[index - 1] + fraction * (samples[index] - samples[index - 1])
    raise RuntimeError("The unload did not cross zero force.")
