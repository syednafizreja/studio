"""One-dimensional bilinear response and a scalar Newton loop.

The bilinear rule follows the OpenSees Steel01 parameters:
Fy, E0, and b, with b the ratio of the post-yield slope to E0.
Hardening is kinematic. This is not a NiTi return map and it is not
the material inside an unrelated structural model unless that model
names Steel01 with these parameters.
"""


def _hardening_modulus(modulus, ratio):
    if ratio < 0.0 or ratio >= 1.0:
        raise ValueError("The hardening ratio b must be in [0, 1).")
    tangent = ratio * modulus
    return tangent, modulus * tangent / (modulus - tangent)


def bilinear_history(strains, modulus, yield_stress, ratio):
    """Return stress at each strain station. The first station is the start.

    strains is the strain path, beginning at zero. The walk is explicit
    between stations: each step is one return.
    """
    if abs(strains[0]) > 0.0:
        raise ValueError("The teaching path starts at zero strain.")
    tangent, hardening = _hardening_modulus(modulus, ratio)
    stress = 0.0
    back = 0.0
    previous = 0.0
    history = [0.0]
    for strain in strains[1:]:
        increment = strain - previous
        trial = stress + modulus * increment
        over = abs(trial - back) - yield_stress
        if over <= 0.0:
            stress = trial
        else:
            direction = 1.0 if (trial - back) > 0.0 else -1.0
            plastic = over / (modulus + hardening)
            stress = trial - modulus * plastic * direction
            back = back + hardening * plastic * direction
        history.append(stress)
        previous = strain
    return history, tangent


def newton_cubic(stiffness, cubic, load, guess=0.0, tolerance=1e-12, limit=20):
    """Solve k u + c u^3 = P. This is a scalar teaching residual.

    It is not a CalculiX increment and it does not validate a shell.
    """
    unknown = guess
    residuals = []
    for _ in range(limit):
        residual = stiffness * unknown + cubic * unknown**3 - load
        residuals.append(residual)
        if abs(residual) <= tolerance:
            return unknown, residuals
        slope = stiffness + 3.0 * cubic * unknown**2
        if slope == 0.0:
            raise RuntimeError("The tangent vanished. The step was not taken.")
        unknown -= residual / slope
    raise RuntimeError("The scalar Newton loop did not meet the residual tolerance.")
