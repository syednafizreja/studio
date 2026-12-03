"""Single-degree oscillator and Newmark average acceleration.

The force and the acceleration series in this module are teaching signals.
They are not recorded ground motions and they are not a code spectrum.
"""

import math


def circular_frequency(stiffness, mass):
    if mass <= 0 or stiffness <= 0:
        raise ValueError("Mass and stiffness must be positive.")
    return math.sqrt(stiffness / mass)


def period(stiffness, mass):
    return 2.0 * math.pi / circular_frequency(stiffness, mass)


def exact_step(force, stiffness, mass, time):
    """Rest initial conditions, then a constant force. Undamped.

    u(t) = (F/k) (1 - cos(omega t))
    """
    omega = circular_frequency(stiffness, mass)
    return (force / stiffness) * (1.0 - math.cos(omega * time))


def newmark(mass, stiffness, force_at, dt, steps, damping=0.0, beta=0.25, gamma=0.5):
    """Average-acceleration Newmark when beta is 1/4 and gamma is 1/2.

    force_at(t) is the applied force, already including any -m ag term
    the caller wants. The function returns displacement at every station,
    including time zero.
    """
    if dt <= 0 or steps < 0:
        raise ValueError("The time step must be positive.")
    displacement = 0.0
    velocity = 0.0
    acceleration = (force_at(0.0) - damping * velocity - stiffness * displacement) / mass
    history = [displacement]
    for step in range(1, steps + 1):
        time = step * dt
        predicted = displacement + dt * velocity + dt * dt * (0.5 - beta) * acceleration
        force = force_at(time)
        # m a + c (v + dt (1-gamma) a + dt gamma a_new) + k (predicted + beta dt^2 a_new) = F
        velocity_known = velocity + dt * (1.0 - gamma) * acceleration
        denominator = mass + damping * gamma * dt + stiffness * beta * dt * dt
        acceleration = (force - damping * velocity_known - stiffness * predicted) / denominator
        displacement = predicted + beta * dt * dt * acceleration
        velocity = velocity_known + dt * gamma * acceleration
        history.append(displacement)
    return history


def teaching_pulse(amplitude, duration, time):
    """One half-sine of acceleration, then zero. Units are m/s^2.

    This is a made teaching pulse. It is not a recorded accelerogram.
    """
    if time < 0.0 or time > duration:
        return 0.0
    return amplitude * math.sin(math.pi * time / duration)
