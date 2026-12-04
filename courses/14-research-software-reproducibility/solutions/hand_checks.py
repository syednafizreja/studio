"""Independent statics for the classroom beam.

These fractions are derived here. They do not call academy_repro.model.
Span 8 m, uniform load 12000 N/m downward, E = 2.1e11 Pa, I = 0.0002 m^4,
section depth 0.3 m so the extreme fibre is 0.15 m from mid-depth.
Self-weight is omitted. Shear deformation is omitted. The result is not a
code check and not a measurement of a real beam.
"""

from fractions import Fraction


def main() -> None:
    span = Fraction(8)
    load = Fraction(12000)
    modulus = Fraction(21, 10) * Fraction(10) ** 11
    inertia = Fraction(2, 10000)
    fibre = Fraction(15, 100)
    reaction = load * span / 2
    moment = load * span**2 / 8
    stress = moment * fibre / inertia
    deflection = 5 * load * span**4 / (384 * modulus * inertia)
    if reaction != Fraction(48000):
        raise SystemExit(f"reaction {reaction}")
    if moment != Fraction(96000):
        raise SystemExit(f"moment {moment}")
    if stress != Fraction(72000000):
        raise SystemExit(f"stress {stress}")
    if deflection != Fraction(8, 525):
        raise SystemExit(f"deflection {deflection}")
    print("reaction_N", int(reaction))
    print("moment_N_m", int(moment))
    print("stress_Pa", int(stress))
    print("deflection_m", format(float(deflection), ".16f"))


if __name__ == "__main__":
    main()
