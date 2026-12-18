# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Analytical check of the shared simply supported beam.

The numbers are written here on purpose, so this program does not import the
JavaScript model. It uses the standard library only. It does not assemble an
element, and the Academy page does not run it.

Assumptions: Euler-Bernoulli beam, small slope, constant EI, simple supports,
uniform downward load, deflection positive downward. No shear deformation.
"""

LENGTH_M = 6.0
INTENSITY_N_PER_M = 4000.0
MODULUS_PA = 200.0e9
WIDTH_M = 0.05
DEPTH_M = 0.2


def _require(name, value, allow_zero=False):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    if value < 0 or (value == 0 and not allow_zero):
        raise ValueError(f"{name} must be positive")


def second_moment():
    _require("width", WIDTH_M)
    _require("depth", DEPTH_M)
    return WIDTH_M * DEPTH_M ** 3 / 12.0


def flexural():
    _require("modulus", MODULUS_PA)
    return MODULUS_PA * second_moment()


def deflection_down_m(x_m, intensity=INTENSITY_N_PER_M, span=LENGTH_M):
    _require("span", span)
    _require("intensity", intensity, allow_zero=True)
    _require("x", x_m, allow_zero=True)
    if x_m > span:
        raise ValueError("x is outside the span")
    return intensity * x_m * (span ** 3 - 2.0 * span * x_m ** 2 + x_m ** 3) / (24.0 * flexural())


def slope_down(x_m, intensity=INTENSITY_N_PER_M, span=LENGTH_M):
    _require("span", span)
    _require("intensity", intensity, allow_zero=True)
    _require("x", x_m, allow_zero=True)
    if x_m > span:
        raise ValueError("x is outside the span")
    return intensity * (span ** 3 - 6.0 * span * x_m ** 2 + 4.0 * x_m ** 3) / (24.0 * flexural())


def main():
    reaction = INTENSITY_N_PER_M * LENGTH_M / 2.0
    moment = INTENSITY_N_PER_M * LENGTH_M ** 2 / 8.0
    down = deflection_down_m(LENGTH_M / 2.0)
    closed = 5.0 * INTENSITY_N_PER_M * LENGTH_M ** 4 / (384.0 * flexural())
    if abs(down - closed) > 1e-12:
        raise SystemExit("midspan polynomial and closed form disagree")
    if abs(deflection_down_m(0.0)) > 1e-15 or abs(deflection_down_m(LENGTH_M)) > 1e-12:
        raise SystemExit("end deflection is not the simple-support condition")
    if abs(slope_down(LENGTH_M / 2.0)) > 1e-12 or abs(slope_down(0.0) + slope_down(LENGTH_M)) > 1e-12:
        raise SystemExit("slope failed the symmetry check")
    transfer = deflection_down_m(LENGTH_M / 2.0, 2500.0)
    if abs(transfer - down * (2500.0 / INTENSITY_N_PER_M)) > 1e-12:
        raise SystemExit("deflection did not scale with intensity")
    print(f"second_moment_m4 {second_moment():.12f}")
    print(f"flexural_rigidity_Nm2 {flexural():.6f}")
    print(f"reaction_N {reaction:.6f}")
    print(f"midspan_moment_Nm {moment:.6f}")
    print(f"mid_shear_N {reaction - INTENSITY_N_PER_M * LENGTH_M / 2.0:.6f}")
    print(f"midspan_mm {down * 1000.0:.6f}")
    print(f"transfer_2500_midspan_mm {transfer * 1000.0:.6f}")
    print("analytical Euler-Bernoulli beam. Not a finite-element run and not a test of a built member.")


if __name__ == "__main__":
    main()
