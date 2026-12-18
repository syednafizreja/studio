"""Time integrators for a scalar oscillator. Average acceleration is the linear reference."""

from academy_dyn.constants import FORCE_N, MASS_KG, STIFFNESS_N_PER_M
from academy_dyn.sdof import circular_frequency, exact_step, natural_period


def newmark(mass, stiffness, force_at, dt, steps, damping=0.0, beta=0.25, gamma=0.5, displacement=0.0, velocity=0.0):
    acceleration = (force_at(0.0) - damping * velocity - stiffness * displacement) / mass
    history = [displacement]
    velocities = [velocity]
    accelerations = [acceleration]
    for step in range(1, steps + 1):
        predicted = displacement + dt * velocity + dt * dt * (0.5 - beta) * acceleration
        velocity_known = velocity + dt * (1.0 - gamma) * acceleration
        denominator = mass + damping * gamma * dt + stiffness * beta * dt * dt
        acceleration = (force_at(step * dt) - damping * velocity_known - stiffness * predicted) / denominator
        displacement = predicted + beta * dt * dt * acceleration
        velocity = velocity_known + dt * gamma * acceleration
        history.append(displacement)
        velocities.append(velocity)
        accelerations.append(acceleration)
    return {"displacement": history, "velocity": velocities, "acceleration": accelerations, "status": 0}


def newmark_system(mass, damping, stiffness, force_at, dt, steps, beta=0.25, gamma=0.5):
    """Average-acceleration Newmark for a linear matrix system. Rest at t = 0.

    Unconditional stability for beta = 1/4 and gamma = 1/2 does not make an
    arbitrary time step accurate. Compare two steps before calling one exact.
    """
    import numpy as np

    mass = np.asarray(mass, dtype=float)
    damping = np.asarray(damping, dtype=float)
    stiffness = np.asarray(stiffness, dtype=float)
    displacement = np.zeros(mass.shape[0])
    velocity = np.zeros(mass.shape[0])
    acceleration = np.linalg.solve(mass, np.asarray(force_at(0.0), dtype=float))
    history = [displacement.copy()]
    velocities = [velocity.copy()]
    accelerations = [acceleration.copy()]
    for step in range(1, steps + 1):
        predicted = displacement + dt * velocity + dt * dt * (0.5 - beta) * acceleration
        velocity_known = velocity + dt * (1.0 - gamma) * acceleration
        effective = mass + damping * gamma * dt + stiffness * beta * dt * dt
        force = np.asarray(force_at(step * dt), dtype=float)
        acceleration = np.linalg.solve(effective, force - damping @ velocity_known - stiffness @ predicted)
        displacement = predicted + beta * dt * dt * acceleration
        velocity = velocity_known + dt * gamma * acceleration
        history.append(displacement.copy())
        velocities.append(velocity.copy())
        accelerations.append(acceleration.copy())
    return {
        "displacement": np.vstack(history),
        "velocity": np.vstack(velocities),
        "acceleration": np.vstack(accelerations),
    }


def central_difference(mass, stiffness, force_at, dt, steps, displacement=0.0, velocity=0.0):
    """Undamped explicit central difference. The stability limit is dt < 2 / omega."""
    acceleration = (force_at(0.0) - stiffness * displacement) / mass
    previous = displacement - dt * velocity + 0.5 * dt * dt * acceleration
    history = [displacement]
    for step in range(steps):
        updated = 2.0 * displacement - previous + dt * dt * (force_at(step * dt) - stiffness * displacement) / mass
        previous = displacement
        displacement = updated
        history.append(displacement)
    return history


def newmark_step_history(steps=20, mass=MASS_KG, stiffness=STIFFNESS_N_PER_M, force=FORCE_N):
    half = natural_period(stiffness, mass) / 2.0
    dt = half / steps
    history = newmark(mass, stiffness, lambda _time: force, dt, steps)
    return {
        "displacement_m": history["displacement"][-1],
        "exact_m": exact_step(half, force, stiffness, mass),
        "dt_s": dt,
        "steps": steps,
    }


def timestep_errors(step_counts=(4, 20, 80)):
    errors = []
    for count in step_counts:
        result = newmark_step_history(count)
        errors.append(abs(result["displacement_m"] - result["exact_m"]))
    return errors


def central_difference_demo(steps=80):
    period = natural_period()
    omega = circular_frequency()
    stable_dt = period / 40.0
    unstable_dt = 1.5 * (2.0 / omega)
    stable = central_difference(MASS_KG, STIFFNESS_N_PER_M, lambda _time: 0.0, stable_dt, steps, displacement=0.01)
    unstable = central_difference(MASS_KG, STIFFNESS_N_PER_M, lambda _time: 0.0, unstable_dt, steps, displacement=0.01)
    return {
        "stable_peak_m": max(abs(value) for value in stable),
        "unstable_peak_m": max(abs(value) for value in unstable),
        "stable_dt_s": stable_dt,
        "unstable_dt_s": unstable_dt,
        "limit_s": 2.0 / omega,
    }
