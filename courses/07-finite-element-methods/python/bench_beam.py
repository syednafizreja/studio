# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Analytical check of the shared simply supported beam.

This file does not run a finite-element solver. The Academy page does not run it.
"""

LENGTH_M = 6.0
INTENSITY_N_PER_M = 4000.0
MODULUS_PA = 200.0e9
WIDTH_M = 0.05
DEPTH_M = 0.2


def second_moment():
    return WIDTH_M * DEPTH_M ** 3 / 12.0


def midspan_down_m(intensity=INTENSITY_N_PER_M, span=LENGTH_M):
    flexural = MODULUS_PA * second_moment()
    return 5.0 * intensity * span ** 4 / (384.0 * flexural)


def main():
    reaction = INTENSITY_N_PER_M * LENGTH_M / 2.0
    moment = INTENSITY_N_PER_M * LENGTH_M ** 2 / 8.0
    down = midspan_down_m()
    print(f"reaction_N {reaction:.6f}")
    print(f"midspan_moment_Nm {moment:.6f}")
    print(f"midspan_mm {down * 1000.0:.6f}")
    print("analytical Euler-Bernoulli beam. Not a finite-element run and not a test of a built member.")


if __name__ == "__main__":
    main()
