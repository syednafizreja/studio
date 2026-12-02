# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching model for Course 03. The same relations are in js/maths.js.
# A scalar spring-mass oscillator written for class.
# Not a building, not a modal analysis, and not a research result.

"""Calculus and differential equations for one pedagogical oscillator.

The module uses the standard library so `python -I` can check it.
SciPy is used only in the separate exercise that calls `solve_ivp`.
"""

from __future__ import annotations

import math

# Classroom oscillator. Mass, stiffness and damping are chosen so that
# omega_n = 10 rad/s and the damping ratio is 1/10 in exact arithmetic.
MASS_KG = 2.0
STIFFNESS_N_PER_M = 200.0
DAMPING_N_S_PER_M = 4.0
X0_M = 0.02
V0_M_S = 0.0

# Cantilever tip used for the chain rule and the partial derivatives.
# delta = P L^3 / (3 E I). These values give 1/750 m in exact arithmetic.
TIP_LOAD_N = 1000.0
TIP_LENGTH_M = 2.0
TIP_MODULUS_PA = 200e9
TIP_INERTIA_M4 = 1e-5

# Rectangle used for the second-moment integral. I = b h^3 / 12 = 4/3750 m^4.
SECTION_B_M = 0.2
SECTION_H_M = 0.4

# Uniform and triangular line loads, kilonewtons per metre.
LOAD_W_KN_PER_M = 12.0
LOAD_LENGTH_M = 4.0

# Cover-plate cost C(t) = 8 t + 18 / t. The unit of C is invented for class.
# It is not a code check and not a currency claim.
COVER_A = 8.0
COVER_B = 18.0

# Cubic spring residual r(x) = k x + beta x^3 - force.
CUBIC_BETA_N_PER_M3 = 50000.0
CUBIC_FORCE_N = 10.0

# Harmonic force used for the steady amplitude.
FORCE_N = 2.0
OFF_RESONANCE_RAD_S = 5.0

# Motion s(t) = t^2 + 3 t. The coefficient 1 has units m/s^2.
# The coefficient 3 has units m/s. t is in seconds.
MOTION_QUADRATIC = 1.0
MOTION_LINEAR = 3.0


def motion(t: float) -> float:
    """Displacement in metres for the classroom motion."""
    return MOTION_QUADRATIC * t * t + MOTION_LINEAR * t


def motion_velocity(t: float) -> float:
    """Derivative of motion, metres per second."""
    return 2.0 * MOTION_QUADRATIC * t + MOTION_LINEAR


def motion_acceleration() -> float:
    """Second derivative of motion. It is constant."""
    return 2.0 * MOTION_QUADRATIC


def forward_difference(f, x: float, h: float) -> float:
    if h == 0.0:
        raise ZeroDivisionError("a difference quotient needs a nonzero step")
    return (f(x + h) - f(x)) / h


def central_difference(f, x: float, h: float) -> float:
    if h == 0.0:
        raise ZeroDivisionError("a central difference needs a nonzero step")
    return (f(x + h) - f(x - h)) / (2.0 * h)


def cover_cost(thickness: float) -> float:
    if thickness <= 0.0:
        raise ValueError("thickness must be positive")
    return COVER_A * thickness + COVER_B / thickness


def cover_cost_derivative(thickness: float) -> float:
    if thickness <= 0.0:
        raise ValueError("thickness must be positive")
    return COVER_A - COVER_B / (thickness * thickness)


def cover_cost_second(thickness: float) -> float:
    if thickness <= 0.0:
        raise ValueError("thickness must be positive")
    return 2.0 * COVER_B / (thickness ** 3)


def cover_optimum() -> float:
    """Stationary point of the cover cost. Second derivative is positive."""
    return math.sqrt(COVER_B / COVER_A)


def newton(f, df, x0: float, steps: int) -> list[float]:
    if steps < 1:
        raise ValueError("Newton needs at least one step")
    x = x0
    history = [x]
    for _ in range(steps):
        slope = df(x)
        if slope == 0.0:
            raise ZeroDivisionError("the tangent is horizontal")
        x = x - f(x) / slope
        history.append(x)
    return history


def square_residual(x: float) -> float:
    return x * x - 2.0


def square_slope(x: float) -> float:
    return 2.0 * x


def cubic_residual(x: float) -> float:
    return (
        STIFFNESS_N_PER_M * x
        + CUBIC_BETA_N_PER_M3 * x * x * x
        - CUBIC_FORCE_N
    )


def cubic_slope(x: float) -> float:
    return STIFFNESS_N_PER_M + 3.0 * CUBIC_BETA_N_PER_M3 * x * x


def spring_work(displacement_m: float, stiffness: float = STIFFNESS_N_PER_M) -> float:
    """Work of a linear spring from 0 to displacement. Integral of k x dx."""
    return 0.5 * stiffness * displacement_m * displacement_m


def uniform_resultant_kN(intensity: float = LOAD_W_KN_PER_M, length: float = LOAD_LENGTH_M) -> float:
    return intensity * length


def uniform_centroid_m(length: float = LOAD_LENGTH_M) -> float:
    return 0.5 * length


def triangular_resultant_kN(peak: float = LOAD_W_KN_PER_M, length: float = LOAD_LENGTH_M) -> float:
    """Resultant of w(x) = (peak / length) * x on [0, length]."""
    return 0.5 * peak * length


def triangular_centroid_m(length: float = LOAD_LENGTH_M) -> float:
    """Centroid measured from the zero-load end."""
    return (2.0 / 3.0) * length


def tip_displacement(
    load_n: float = TIP_LOAD_N,
    length_m: float = TIP_LENGTH_M,
    modulus_pa: float = TIP_MODULUS_PA,
    inertia_m4: float = TIP_INERTIA_M4,
) -> float:
    """Cantilever tip displacement P L^3 / (3 E I), metres."""
    return load_n * length_m ** 3 / (3.0 * modulus_pa * inertia_m4)


def tip_partial_load(length_m: float = TIP_LENGTH_M, modulus_pa: float = TIP_MODULUS_PA, inertia_m4: float = TIP_INERTIA_M4) -> float:
    return length_m ** 3 / (3.0 * modulus_pa * inertia_m4)


def tip_partial_length(
    load_n: float = TIP_LOAD_N,
    length_m: float = TIP_LENGTH_M,
    modulus_pa: float = TIP_MODULUS_PA,
    inertia_m4: float = TIP_INERTIA_M4,
) -> float:
    return load_n * length_m * length_m / (modulus_pa * inertia_m4)


def tip_partial_modulus(
    load_n: float = TIP_LOAD_N,
    length_m: float = TIP_LENGTH_M,
    modulus_pa: float = TIP_MODULUS_PA,
    inertia_m4: float = TIP_INERTIA_M4,
) -> float:
    return -load_n * length_m ** 3 / (3.0 * modulus_pa * modulus_pa * inertia_m4)


def tip_partial_inertia(
    load_n: float = TIP_LOAD_N,
    length_m: float = TIP_LENGTH_M,
    modulus_pa: float = TIP_MODULUS_PA,
    inertia_m4: float = TIP_INERTIA_M4,
) -> float:
    return -load_n * length_m ** 3 / (3.0 * modulus_pa * inertia_m4 * inertia_m4)


def second_moment(breadth: float = SECTION_B_M, depth: float = SECTION_H_M) -> float:
    return breadth * depth ** 3 / 12.0


def partial_breadth(depth: float = SECTION_H_M) -> float:
    return depth ** 3 / 12.0


def partial_depth(breadth: float = SECTION_B_M, depth: float = SECTION_H_M) -> float:
    return breadth * depth * depth / 4.0


def section_gradient(breadth: float = SECTION_B_M, depth: float = SECTION_H_M) -> tuple[float, float]:
    return (partial_breadth(depth), partial_depth(breadth, depth))


def directional_derivative(grad: tuple[float, float], angle_rad: float) -> float:
    return grad[0] * math.cos(angle_rad) + grad[1] * math.sin(angle_rad)


def riemann(f, a: float, b: float, n: int, rule: str) -> float:
    if n < 1:
        raise ValueError("a Riemann sum needs at least one panel")
    width = (b - a) / n
    total = 0.0
    for i in range(n):
        if rule == "left":
            sample = a + i * width
        elif rule == "right":
            sample = a + (i + 1) * width
        elif rule == "mid":
            sample = a + (i + 0.5) * width
        else:
            raise ValueError("rule must be left, right, or mid")
        total += f(sample) * width
    return total


def trapezoid(f, a: float, b: float, n: int) -> float:
    if n < 1:
        raise ValueError("trapezoidal integration needs at least one panel")
    width = (b - a) / n
    total = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        total += f(a + i * width)
    return total * width


def simpson(f, a: float, b: float, n: int) -> float:
    if n < 2 or n % 2 != 0:
        raise ValueError("Simpson's rule needs a positive even number of panels")
    width = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        weight = 4.0 if i % 2 else 2.0
        total += weight * f(a + i * width)
    return total * width / 3.0


def natural_frequency(stiffness: float = STIFFNESS_N_PER_M, mass: float = MASS_KG) -> float:
    if mass <= 0.0 or stiffness < 0.0:
        raise ValueError("mass must be positive and stiffness must not be negative")
    return math.sqrt(stiffness / mass)


def damping_ratio(
    damping: float = DAMPING_N_S_PER_M,
    stiffness: float = STIFFNESS_N_PER_M,
    mass: float = MASS_KG,
) -> float:
    return damping / (2.0 * math.sqrt(stiffness * mass))


def damped_frequency(
    damping: float = DAMPING_N_S_PER_M,
    stiffness: float = STIFFNESS_N_PER_M,
    mass: float = MASS_KG,
) -> float:
    wn = natural_frequency(stiffness, mass)
    zeta = damping_ratio(damping, stiffness, mass)
    gap = 1.0 - zeta * zeta
    if gap <= 0.0:
        raise ValueError("the damped frequency is real only when zeta < 1")
    return wn * math.sqrt(gap)


def characteristic(mass: float, damping: float, stiffness: float) -> dict[str, float | str]:
    """Roots of m r^2 + c r + k = 0, from substituting x = exp(r t)."""
    disc = damping * damping - 4.0 * mass * stiffness
    real = -damping / (2.0 * mass)
    if disc > 0.0:
        split = math.sqrt(disc) / (2.0 * mass)
        return {"kind": "overdamped", "real": real, "imag": 0.0, "r1": real + split, "r2": real - split}
    if disc == 0.0:
        return {"kind": "critical", "real": real, "imag": 0.0, "r1": real, "r2": real}
    imag = math.sqrt(-disc) / (2.0 * mass)
    return {"kind": "underdamped", "real": real, "imag": imag, "r1": real, "r2": real}


def free_response(
    t: float,
    mass: float = MASS_KG,
    damping: float = DAMPING_N_S_PER_M,
    stiffness: float = STIFFNESS_N_PER_M,
    x0: float = X0_M,
    v0: float = V0_M_S,
) -> tuple[float, float, float]:
    """Displacement, velocity and acceleration for a free linear oscillator.

    Underdamped, critical and overdamped closed forms. The acceleration is
    returned from the equation of motion, not from a second numerical derivative.
    """
    wn = natural_frequency(stiffness, mass)
    zeta = damping_ratio(damping, stiffness, mass)
    if zeta < 1.0:
        wd = wn * math.sqrt(1.0 - zeta * zeta)
        decay = math.exp(-zeta * wn * t)
        amplitude = x0
        slope = (v0 + zeta * wn * x0) / wd
        cosine = math.cos(wd * t)
        sine = math.sin(wd * t)
        x = decay * (amplitude * cosine + slope * sine)
        v = -zeta * wn * x + decay * (-amplitude * wd * sine + slope * wd * cosine)
    elif zeta == 1.0:
        decay = math.exp(-wn * t)
        amplitude = x0
        slope = v0 + wn * x0
        x = (amplitude + slope * t) * decay
        v = slope * decay - wn * x
    else:
        roots = characteristic(mass, damping, stiffness)
        r1 = float(roots["r1"])
        r2 = float(roots["r2"])
        c1 = (v0 - r2 * x0) / (r1 - r2)
        c2 = x0 - c1
        x = c1 * math.exp(r1 * t) + c2 * math.exp(r2 * t)
        v = c1 * r1 * math.exp(r1 * t) + c2 * r2 * math.exp(r2 * t)
    a = (-damping * v - stiffness * x) / mass
    return (x, v, a)


def energy(x: float, v: float, mass: float = MASS_KG, stiffness: float = STIFFNESS_N_PER_M) -> float:
    return 0.5 * mass * v * v + 0.5 * stiffness * x * x


def steady_amplitude(
    force_n: float,
    omega: float,
    mass: float = MASS_KG,
    damping: float = DAMPING_N_S_PER_M,
    stiffness: float = STIFFNESS_N_PER_M,
) -> float:
    """Amplitude of the steady particular solution for F0 cos(omega t)."""
    elastic = stiffness - mass * omega * omega
    viscous = damping * omega
    return force_n / math.sqrt(elastic * elastic + viscous * viscous)


def steady_phase(
    omega: float,
    mass: float = MASS_KG,
    damping: float = DAMPING_N_S_PER_M,
    stiffness: float = STIFFNESS_N_PER_M,
) -> float:
    """Phase lag in x = X cos(omega t - phase). Radians."""
    return math.atan2(damping * omega, stiffness - mass * omega * omega)


def magnification(
    force_n: float,
    omega: float,
    mass: float = MASS_KG,
    damping: float = DAMPING_N_S_PER_M,
    stiffness: float = STIFFNESS_N_PER_M,
) -> float:
    static = force_n / stiffness
    return steady_amplitude(force_n, omega, mass, damping, stiffness) / static


def oscillator_deriv(t: float, y: tuple[float, float], mass: float, damping: float, stiffness: float, force) -> tuple[float, float]:
    x, v = y
    a = (force(t) - damping * v - stiffness * x) / mass
    return (v, a)


def _add(y: tuple[float, float], k: tuple[float, float], scale: float) -> tuple[float, float]:
    return (y[0] + scale * k[0], y[1] + scale * k[1])


def euler_step(y, dt, deriv, t):
    return _add(y, deriv(t, y), dt)


def heun_step(y, dt, deriv, t):
    k1 = deriv(t, y)
    trial = _add(y, k1, dt)
    k2 = deriv(t + dt, trial)
    return (
        y[0] + 0.5 * dt * (k1[0] + k2[0]),
        y[1] + 0.5 * dt * (k1[1] + k2[1]),
    )


def rk4_step(y, dt, deriv, t):
    k1 = deriv(t, y)
    k2 = deriv(t + 0.5 * dt, _add(y, k1, 0.5 * dt))
    k3 = deriv(t + 0.5 * dt, _add(y, k2, 0.5 * dt))
    k4 = deriv(t + dt, _add(y, k3, dt))
    return (
        y[0] + (dt / 6.0) * (k1[0] + 2.0 * k2[0] + 2.0 * k3[0] + k4[0]),
        y[1] + (dt / 6.0) * (k1[1] + 2.0 * k2[1] + 2.0 * k3[1] + k4[1]),
    )


def integrate(step, y0: tuple[float, float], t0: float, dt: float, n: int, deriv):
    y = (y0[0], y0[1])
    rows = [(t0, y[0], y[1])]
    t = t0
    for i in range(n):
        y = step(y, dt, deriv, t)
        t = t0 + (i + 1) * dt
        rows.append((t, y[0], y[1]))
    return rows


def undamped_period_error(step, n: int = 200) -> float:
    """Absolute displacement error at one undamped period."""
    mass = MASS_KG
    stiffness = STIFFNESS_N_PER_M
    period = 2.0 * math.pi / natural_frequency(stiffness, mass)
    dt = period / n

    def deriv(t, y):
        return oscillator_deriv(t, y, mass, 0.0, stiffness, lambda _t: 0.0)

    rows = integrate(step, (X0_M, V0_M_S), 0.0, dt, n, deriv)
    t_end, x_num, _v = rows[-1]
    x_exact, _ve, _a = free_response(t_end, mass, 0.0, stiffness, X0_M, V0_M_S)
    return abs(x_num - x_exact)


def euler_energy_ratio(n: int = 50) -> float:
    """Energy after one undamped period, divided by the initial energy.

    Forward Euler on this oscillator adds energy. A ratio above 1 is the
    demonstration. It is not a physical source of energy.
    """
    mass = MASS_KG
    stiffness = STIFFNESS_N_PER_M
    period = 2.0 * math.pi / natural_frequency(stiffness, mass)
    dt = period / n

    def deriv(t, y):
        return oscillator_deriv(t, y, mass, 0.0, stiffness, lambda _t: 0.0)

    rows = integrate(euler_step, (X0_M, V0_M_S), 0.0, dt, n, deriv)
    _t, x, v = rows[-1]
    return energy(x, v, mass, stiffness) / energy(X0_M, V0_M_S, mass, stiffness)


def scalar_exact(t: float, x0: float = X0_M, rate: float = 2.0) -> float:
    """Solution of x' = -rate x, x(0) = x0."""
    return x0 * math.exp(-rate * t)


def scalar_euler(x0: float, rate: float, dt: float, n: int) -> float:
    x = x0
    for _ in range(n):
        x = x + dt * (-rate * x)
    return x


def force_dimensions_ok() -> bool:
    """Every term in m x'' + c x' + k x = F has the newton exponent (kg, m, s).

    Exponents are integers. There is no tolerance. A mismatch is a wrong unit,
    not a small numerical error.
    """
    newton = (1, 1, -2)
    mass = (1, 0, 0)
    acceleration = (0, 1, -2)
    damping = (1, 0, -1)
    velocity = (0, 1, -1)
    stiffness = (1, 0, -2)
    displacement = (0, 1, 0)
    inertia = tuple(a + b for a, b in zip(mass, acceleration))
    dashpot = tuple(a + b for a, b in zip(damping, velocity))
    spring = tuple(a + b for a, b in zip(stiffness, displacement))
    frequency = (0, 0, -1)
    k_over_m = tuple(a - b for a, b in zip(stiffness, mass))
    sqrt_k_over_m = (k_over_m[0] // 2, k_over_m[1] // 2, k_over_m[2] // 2)
    return inertia == newton and dashpot == newton and spring == newton and sqrt_k_over_m == frequency


def snapshot() -> dict[str, float]:
    """Numbers shared with the JavaScript twin. Same formulas, same order."""
    roots = newton(square_residual, square_slope, 1.0, 6)
    cubic = newton(cubic_residual, cubic_slope, 0.05, 8)
    x_free, v_free, a_free = free_response(0.0)
    wn = natural_frequency()
    quarter = math.pi / (2.0 * wn)
    x_quarter, _v, _a = free_response(quarter, damping=0.0)
    return {
        "s_at_2": motion(2.0),
        "v_at_2": motion_velocity(2.0),
        "a_constant": motion_acceleration(),
        "quotient_t2_h01": forward_difference(motion, 2.0, 0.1),
        "central_at_1": central_difference(motion, 1.0, 1e-3),
        "forward_error_h": forward_difference(motion, 2.0, 0.1) - motion_velocity(2.0),
        "work_j": spring_work(X0_M),
        "uniform_resultant_kN": uniform_resultant_kN(),
        "uniform_centroid_m": uniform_centroid_m(),
        "triangular_resultant_kN": triangular_resultant_kN(),
        "triangular_centroid_m": triangular_centroid_m(),
        "tip_m": tip_displacement(),
        "tip_partial_length": tip_partial_length(),
        "section_i": second_moment(),
        "partial_b": partial_breadth(),
        "partial_h": partial_depth(),
        "omega_n": wn,
        "zeta": damping_ratio(),
        "omega_d": damped_frequency(),
        "x_at_0": x_free,
        "v_at_0": v_free,
        "a_at_0": a_free,
        "x_undamped_quarter": x_quarter,
        "energy_j": energy(X0_M, V0_M_S),
        "cover_t": cover_optimum(),
        "cover_cost": cover_cost(cover_optimum()),
        "newton_residual": square_residual(roots[-1]),
        "cubic_residual": cubic_residual(cubic[-1]),
        "cubic_root": cubic[-1],
        "euler_scalar": scalar_euler(X0_M, 2.0, 0.1, 5),
        "exact_scalar": scalar_exact(0.5),
        "rk4_period_error": undamped_period_error(rk4_step, 200),
        "heun_period_error": undamped_period_error(heun_step, 200),
        "euler_period_error": undamped_period_error(euler_step, 200),
        "euler_energy_ratio": euler_energy_ratio(50),
        "resonance_amplitude": steady_amplitude(FORCE_N, wn),
        "magnification": magnification(FORCE_N, wn),
        "off_resonance_amplitude": steady_amplitude(FORCE_N, OFF_RESONANCE_RAD_S),
        "simpson_cubic_exact": simpson(lambda t: t * t, 0.0, 1.0, 2),
        "trapezoid_two_panels": trapezoid(lambda t: t * t, 0.0, 1.0, 2),
        "dimensions_ok": 1.0 if force_dimensions_ok() else 0.0,
    }
