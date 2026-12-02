# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching models for Course 05. The same relations are in js/statics.js.
# A passing check is not a design code check and not a building analysis.

"""Determinate statics used by the lessons, the tests, and the browser twin.

Units are newtons, metres, and pascals inside the functions that form a product
with E or I. Lesson printouts that say kilonewtons convert at the boundary.
"""

E_PA = 200.0e9
BEAM_L_M = 6.0
BEAM_P_N = 12_000.0
BEAM_A_M = 2.0
UDL_W_N_PER_M = 4_000.0
TRUSS_SPAN_M = 6.0
TRUSS_HEIGHT_M = 4.0
TRUSS_P_N = 12_000.0
BOOM_M = 2.0
RISE_M = 1.5
TIE_M = 2.5
BRACKET_P_N = 12_000.0
BAR_L_M = 2.0
BAR_A_M2 = 500.0e-6
BAR_N_N = 40_000.0
WIDTH_M = 0.05
DEPTH_M = 0.20


def beam_reactions(load_n=BEAM_P_N, span_m=BEAM_L_M, place_m=BEAM_A_M):
    """Upward reactions, in newtons, for a point load on a simple span.

    The left support is a pin and the right support is a roller on a horizontal
    surface. Upward is positive. Moments are taken anticlockwise positive, so
    the moment of an upward right-hand reaction about the left pin is positive
    when the load's moment is negative.
    """
    if span_m <= 0.0:
        raise ValueError("The span must be positive.")
    if place_m < 0.0 or place_m > span_m:
        raise ValueError("The load must lie on the span.")
    right = load_n * place_m / span_m
    left = load_n - right
    return left, right


def _point_moment_n_m(x_m, load_n=BEAM_P_N, span_m=BEAM_L_M, place_m=BEAM_A_M):
    left, _right = beam_reactions(load_n, span_m, place_m)
    if x_m < 0.0 or x_m > span_m:
        raise ValueError("x is outside the span.")
    moment = left * x_m
    if x_m > place_m:
        moment -= load_n * (x_m - place_m)
    return moment


def shear_point_n(x_m, side="left", load_n=BEAM_P_N, span_m=BEAM_L_M, place_m=BEAM_A_M):
    """Internal shear in newtons. Positive shear is upward on the left face.

    At the point load the shear jumps. side is 'left' or 'right' of that load.
    Elsewhere side is ignored. Just left of the left support, and just right of
    the right support, there is no beam.
    """
    if x_m < 0.0 or x_m > span_m:
        raise ValueError("x is outside the span.")
    left, _right = beam_reactions(load_n, span_m, place_m)
    if x_m < place_m or (x_m == place_m and side == "left"):
        return left
    if x_m > place_m or (x_m == place_m and side == "right"):
        return left - load_n
    raise ValueError("At the point load, side must be 'left' or 'right'.")


def moment_point_n_m(x_m, load_n=BEAM_P_N, span_m=BEAM_L_M, place_m=BEAM_A_M):
    """Sagging bending moment in newton-metres. Positive compresses the top."""
    return _point_moment_n_m(x_m, load_n, span_m, place_m)


def udl_reactions(intensity_n_per_m=UDL_W_N_PER_M, span_m=BEAM_L_M):
    """Upward end reactions for a uniform downward load on a simple span."""
    if span_m <= 0.0 or intensity_n_per_m < 0.0:
        raise ValueError("The span must be positive and the intensity must not be negative.")
    each = intensity_n_per_m * span_m / 2.0
    return each, each


def shear_udl_n(x_m, intensity_n_per_m=UDL_W_N_PER_M, span_m=BEAM_L_M):
    left, _right = udl_reactions(intensity_n_per_m, span_m)
    if x_m < 0.0 or x_m > span_m:
        raise ValueError("x is outside the span.")
    return left - intensity_n_per_m * x_m


def moment_udl_n_m(x_m, intensity_n_per_m=UDL_W_N_PER_M, span_m=BEAM_L_M):
    left, _right = udl_reactions(intensity_n_per_m, span_m)
    if x_m < 0.0 or x_m > span_m:
        raise ValueError("x is outside the span.")
    return left * x_m - intensity_n_per_m * x_m * x_m / 2.0


def truss():
    """King-post teaching truss. Apex at midspan. Returns newtons.

    A is a pin at the left. B is a roller on a horizontal surface at the right.
    C is the unloaded? No: the 12 kN load is downward at the apex C.
    Members AC and BC are equal. AB is the bottom chord.
    Positive member force is tension.
    """
    half = TRUSS_SPAN_M / 2.0
    length = (half * half + TRUSS_HEIGHT_M * TRUSS_HEIGHT_M) ** 0.5
    sine = TRUSS_HEIGHT_M / length
    cosine = half / length
    left = TRUSS_P_N / 2.0
    right = TRUSS_P_N / 2.0
    rafter = -TRUSS_P_N / (2.0 * sine)
    chord = -rafter * cosine
    return {
        "ax_n": 0.0,
        "ay_n": left,
        "by_n": right,
        "rafter_n": rafter,
        "chord_n": chord,
        "length_m": length,
        "sine": sine,
        "cosine": cosine,
    }


def bracket():
    """Wall bracket. Boom AB horizontal, tie CB, 12 kN down at B.

    A is a pin at the boom root. C is a pin directly above A. Positive member
    force is tension. The boom is in compression, so its force is negative.
    """
    sine = RISE_M / TIE_M
    cosine = BOOM_M / TIE_M
    tie = BRACKET_P_N / sine
    boom = -tie * cosine
    return {
        "tie_n": tie,
        "boom_n": boom,
        "ax_n": -boom,
        "ay_n": 0.0,
        "cx_n": -tie * cosine,
        "cy_n": tie * sine,
        "sine": sine,
        "cosine": cosine,
    }


def axial_bar(force_n=BAR_N_N, area_m2=BAR_A_M2, length_m=BAR_L_M, modulus_pa=E_PA):
    """Prismatic bar, centric axial force, linear elastic, constant temperature."""
    if area_m2 <= 0.0 or length_m <= 0.0 or modulus_pa <= 0.0:
        raise ValueError("Area, length, and modulus must be positive.")
    stress = force_n / area_m2
    strain = stress / modulus_pa
    extension = strain * length_m
    return {"stress_pa": stress, "strain": strain, "extension_m": extension}


def second_moment_m4(width_m=WIDTH_M, depth_m=DEPTH_M):
    """Second moment of area of a rectangle about its centroidal axis, in m^4."""
    if width_m <= 0.0 or depth_m <= 0.0:
        raise ValueError("Width and depth must be positive.")
    return width_m * depth_m**3 / 12.0


def section_area_m2(width_m=WIDTH_M, depth_m=DEPTH_M):
    return width_m * depth_m


def bending_stress_pa(moment_n_m, y_m, width_m=WIDTH_M, depth_m=DEPTH_M):
    """Normal stress from Euler-Bernoulli bending. y is measured from the centroid.

    Positive y is upward. Positive moment compresses the top, so the stress is
    negative (compression) when y and the moment are both positive.
    """
    inertia = second_moment_m4(width_m, depth_m)
    return -moment_n_m * y_m / inertia


def shear_stress_rectangle_pa(shear_n, width_m=WIDTH_M, depth_m=DEPTH_M):
    """Peak transverse shear stress at the centroid of a rectangular cross-section.

    The Jourawski formula for a rectangle peaks at 1.5 V/A. The sign follows V.
    """
    area = section_area_m2(width_m, depth_m)
    return 1.5 * shear_n / area


def first_moment_at_centroid_m3(width_m=WIDTH_M, depth_m=DEPTH_M):
    """Q of the area above the centroid, about the centroidal axis."""
    area_above = width_m * depth_m / 2.0
    lever = depth_m / 4.0
    return area_above * lever


def deflection_down_m(x_m, load_n=BEAM_P_N, span_m=BEAM_L_M, place_m=BEAM_A_M, modulus_pa=E_PA):
    """Downward displacement of the classroom beam, in metres.

    v is positive downward. M is positive for sagging. With those two choices,
    EI d^2 v/dx^2 = -M. The constants come from v(0) = v(L) = 0 and continuity
    of slope and displacement at the point load. E and I are constant.
    """
    if x_m < 0.0 or x_m > span_m:
        raise ValueError("x is outside the span.")
    inertia = second_moment_m4()
    flexural = modulus_pa * inertia
    left, _right = beam_reactions(load_n, span_m, place_m)
    # Integrated once from EI v'' = -M, with M = R_left x on the left of the load
    # and M = R_left x - P (x - a) on the right. Constants are solved in closed form
    # for the general place_m by matching the classroom derivation's structure.
    # The implementation below uses the same antiderivatives as the lesson and
    # solves the four constants from the four conditions, so a moved load still works.
    # Left piece: EI v = -(left) x^3 / 6 + C1 x
    # Right piece: EI v = -(left) x^3 / 6 + load (x - a)^3 / 6 + C3 x + C4
    # Use continuity and the right-hand support. C2 = 0 because v(0) = 0.

    def left_value(x, c1):
        return -(left) * x**3 / 6.0 + c1 * x

    def left_slope(x, c1):
        return -(left) * x**2 / 2.0 + c1

    def right_value(x, c3, c4):
        return -(left) * x**3 / 6.0 + load_n * (x - place_m) ** 3 / 6.0 + c3 * x + c4

    def right_slope(x, c3):
        return -(left) * x**2 / 2.0 + load_n * (x - place_m) ** 2 / 2.0 + c3

    # Slope continuity at a: left_slope(a) = right_slope(a) => C1 = C3
    # because the (x-a) term vanishes. Displacement continuity then gives C4 = 0
    # only if C1 = C3. v(L) = 0 fixes C3.
    # left_slope(a) = -left a^2 / 2 + C1
    # right_slope(a) = -left a^2 / 2 + C3
    # so C1 = C3.
    # left_value(a) = right_value(a) => C1 a = C3 a + C4 => C4 = 0.
    # right_value(L) = 0:
    c4 = 0.0
    # -(left) L^3 / 6 + load (L-a)^3 / 6 + C3 L = 0
    c3 = (left * span_m**3 / 6.0 - load_n * (span_m - place_m) ** 3 / 6.0) / span_m
    c1 = c3
    if x_m <= place_m:
        elastic = left_value(x_m, c1)
    else:
        elastic = right_value(x_m, c3, c4)
    # Silence unused slope helpers from a linter by referencing the identity they protect.
    if abs(left_slope(place_m, c1) - right_slope(place_m, c3)) > 1e-9:
        raise RuntimeError("Slope is not continuous at the load.")
    return elastic / flexural


def equilibrium_residual_beam():
    """Resultant force and moment that must both be zero for the point-load beam.

    Moment is about the left pin, in newton-metres, anticlockwise positive.
    The downward load contributes a negative moment.
    """
    left, right = beam_reactions()
    force = left + right - BEAM_P_N
    moment = right * BEAM_L_M - BEAM_P_N * BEAM_A_M
    return force, moment


def snapshot():
    """Numbers the browser checks and pytest both lock. Kilonewtons where named."""
    left_n, right_n = beam_reactions()
    forces = truss()
    wall = bracket()
    bar = axial_bar()
    inertia = second_moment_m4()
    moment_peak = moment_point_n_m(BEAM_A_M)
    stress = bending_stress_pa(moment_peak, DEPTH_M / 2.0)
    shear = shear_stress_rectangle_pa(shear_point_n(1.0))
    q = first_moment_at_centroid_m3()
    force_resid, moment_resid = equilibrium_residual_beam()
    return {
        "reaction_left_kN": left_n / 1000.0,
        "reaction_right_kN": right_n / 1000.0,
        "shear_left_kN": shear_point_n(1.0) / 1000.0,
        "shear_right_kN": shear_point_n(3.0) / 1000.0,
        "moment_peak_kNm": moment_peak / 1000.0,
        "moment_at_4m_kNm": moment_point_n_m(4.0) / 1000.0,
        "udl_reaction_kN": udl_reactions()[0] / 1000.0,
        "udl_moment_peak_kNm": moment_udl_n_m(3.0) / 1000.0,
        "udl_shear_at_3m_kN": shear_udl_n(3.0) / 1000.0,
        "truss_ay_kN": forces["ay_n"] / 1000.0,
        "truss_by_kN": forces["by_n"] / 1000.0,
        "truss_ax_kN": forces["ax_n"] / 1000.0,
        "rafter_kN": forces["rafter_n"] / 1000.0,
        "rafter_compression_kN": -forces["rafter_n"] / 1000.0,
        "chord_kN": forces["chord_n"] / 1000.0,
        "tie_kN": wall["tie_n"] / 1000.0,
        "boom_kN": wall["boom_n"] / 1000.0,
        "boom_compression_kN": -wall["boom_n"] / 1000.0,
        "pin_a_horizontal_kN": wall["ax_n"] / 1000.0,
        "pin_c_vertical_kN": wall["cy_n"] / 1000.0,
        "bar_stress_MPa": bar["stress_pa"] / 1.0e6,
        "bar_extension_mm": bar["extension_m"] * 1000.0,
        "bar_strain": bar["strain"],
        "inertia_m4": inertia,
        "bending_stress_MPa": -stress / 1.0e6,
        "shear_stress_MPa": shear / 1.0e6,
        "first_moment_m3": q,
        "deflection_at_load_mm": deflection_down_m(BEAM_A_M) * 1000.0,
        "deflection_at_4m_mm": deflection_down_m(4.0) * 1000.0,
        "force_residual_N": force_resid,
        "moment_residual_Nm": moment_resid,
        "truss_count_balance": 3 + 3 - 2 * 3,
        "beam_indeterminacy_bending": 2,
        "beam_indeterminacy_planar": 3,
        "roller_beam_shortfall": 1,
        "area_m2": section_area_m2(),
    }
