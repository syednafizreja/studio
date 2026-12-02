# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# The equations match js/foundations.js.
# Theta is measured from the positive x-axis, anticlockwise, in degrees.
# Positive x points right. Positive y points up.
# In 3D, positive z points toward the reader. Azimuth is in the horizontal
# xz plane from +x toward +z. Elevation is from that plane toward +y.

"""Quantities, vectors, and the two-cable joint used by course 01."""

import math

G_M_S2 = 9.81
RESIDUAL_TOL_KN = 5e-4

_FAMILY = {
    "N": "force",
    "kN": "force",
    "m": "length",
    "mm": "length",
    "kg": "mass",
    "g": "mass",
    "s": "time",
}
_TO_SI = {
    "N": 1.0,
    "kN": 1000.0,
    "m": 1.0,
    "mm": 0.001,
    "kg": 1.0,
    "g": 0.001,
    "s": 1.0,
}

WORKED_JOINT = {
    "load_kN": 10.0,
    "above_negative_x_deg": 30.0,
    "above_positive_x_deg": 45.0,
}
MINI_PROJECT = {
    "load_kN": 8.0,
    "above_negative_x_deg": 40.0,
    "above_positive_x_deg": 60.0,
}


def _finite(name, value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a finite number")
    if not math.isfinite(value):
        raise TypeError(f"{name} must be a finite number")
    return float(value)


def vec(x, y, z=0.0):
    return (_finite("x", x), _finite("y", y), _finite("z", z))


def magnitude(vector):
    x, y, z = vector
    return math.sqrt(x * x + y * y + z * z)


def add(left, right):
    return tuple(a + b for a, b in zip(left, right))


def sub(left, right):
    return tuple(a - b for a, b in zip(left, right))


def scale(vector, factor):
    factor = _finite("factor", factor)
    return tuple(component * factor for component in vector)


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def unit(vector):
    length = magnitude(vector)
    if length == 0:
        raise ValueError("a zero vector has no direction")
    return scale(vector, 1.0 / length)


def components_2d(force, theta_deg):
    force = _finite("force", force)
    theta = math.radians(_finite("theta_deg", theta_deg))
    return (force * math.cos(theta), force * math.sin(theta), 0.0)


def components_3d(force, azimuth_deg, elevation_deg):
    force = _finite("force", force)
    azimuth = math.radians(_finite("azimuth_deg", azimuth_deg))
    elevation = math.radians(_finite("elevation_deg", elevation_deg))
    horizontal = force * math.cos(elevation)
    return (
        horizontal * math.cos(azimuth),
        force * math.sin(elevation),
        horizontal * math.sin(azimuth),
    )


def convert_unit(value, from_unit, to_unit):
    value = _finite("value", value)
    if from_unit not in _FAMILY or to_unit not in _FAMILY:
        unknown = from_unit if from_unit not in _FAMILY else to_unit
        raise ValueError(f"unknown unit {unknown}")
    if _FAMILY[from_unit] != _FAMILY[to_unit]:
        raise ValueError(f"cannot convert {from_unit} to {to_unit}")
    return value * _TO_SI[from_unit] / _TO_SI[to_unit]


def add_quantities(terms):
    if not terms:
        raise ValueError("nothing to add")
    unit = terms[0][1]
    if unit not in _FAMILY:
        raise ValueError(f"unknown unit {unit}")
    total = 0.0
    for value, term_unit in terms:
        if term_unit != unit:
            raise ValueError(f"cannot add {term_unit} to {unit}")
        total += _finite("value", value)
    return total, unit


def weight_n(mass_kg, g=G_M_S2):
    mass_kg = _finite("mass_kg", mass_kg)
    g = _finite("g", g)
    if mass_kg < 0:
        raise ValueError("mass cannot be negative")
    if not g > 0:
        raise ValueError("g must be positive")
    return mass_kg * g


def verbal_cable_angles(above_negative_x_deg, above_positive_x_deg):
    above_negative = _finite("above_negative_x_deg", above_negative_x_deg)
    above_positive = _finite("above_positive_x_deg", above_positive_x_deg)
    if not 0 <= above_negative < 180:
        raise ValueError("the rise above the negative horizontal must be from 0 up to, but not including, 180 degrees")
    if not 0 <= above_positive < 180:
        raise ValueError("the rise above the positive horizontal must be from 0 up to, but not including, 180 degrees")
    return 180.0 - above_negative, above_positive


def two_cable_joint(load_kn, theta_a_deg, theta_b_deg):
    """Solve ΣFx = 0 and ΣFy = 0 for two cable tensions.

    The matrix is
        cos A, cos B
        sin A, sin B
    times (TA, TB), equal to (0, load).
    """
    load = _finite("load_kn", load_kn)
    if load < 0:
        raise ValueError("load_kn is the downward load and cannot be negative")
    theta_a = math.radians(_finite("theta_a_deg", theta_a_deg))
    theta_b = math.radians(_finite("theta_b_deg", theta_b_deg))
    cos_a = math.cos(theta_a)
    sin_a = math.sin(theta_a)
    cos_b = math.cos(theta_b)
    sin_b = math.sin(theta_b)
    det = cos_a * sin_b - cos_b * sin_a
    if abs(det) < 1e-12:
        raise ValueError("the two directions are parallel, so two cables along them cannot balance a general load")
    tension_a = (-load * cos_b) / det
    tension_b = (load * cos_a) / det
    force_a = components_2d(tension_a, theta_a_deg)
    force_b = components_2d(tension_b, theta_b_deg)
    weight = (0.0, -load, 0.0)
    residual = (
        force_a[0] + force_b[0] + weight[0],
        force_a[1] + force_b[1] + weight[1],
        force_a[2] + force_b[2] + weight[2],
    )
    return {
        "tension_a": tension_a,
        "tension_b": tension_b,
        "theta_a_deg": theta_a_deg,
        "theta_b_deg": theta_b_deg,
        "force_a": force_a,
        "force_b": force_b,
        "load": weight,
        "residual": residual,
        "residual_magnitude": magnitude(residual),
    }


def joint_from_words(spec):
    theta_a, theta_b = verbal_cable_angles(
        spec["above_negative_x_deg"], spec["above_positive_x_deg"]
    )
    return two_cable_joint(spec["load_kN"], theta_a, theta_b)


def worked_joint():
    return joint_from_words(WORKED_JOINT)


def mini_project():
    return joint_from_words(MINI_PROJECT)


def format_force(value, digits=3):
    """Match the half-up-toward-positive rounding used in js/foundations.js."""
    value = _finite("value", value)
    scale = 10 ** digits
    scaled = value * scale
    if scaled >= 0:
        rounded = math.floor(scaled + 0.5) / scale
    else:
        rounded = math.ceil(scaled - 0.5) / scale
    if rounded == 0:
        rounded = 0.0
    return f"{rounded:.{digits}f}"
