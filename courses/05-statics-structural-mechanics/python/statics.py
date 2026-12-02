# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching models for Course 05. The same relations are in js/statics.js.
# A passing check is not a design code check and not a building analysis.

"""Determinate statics used by the lessons, the tests, and the browser twin.

Units are newtons, metres, and pascals inside the functions that form a product
with E or I. Lesson printouts that say kilonewtons convert at the boundary.
"""

import math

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
NU = 0.30
ALPHA_PER_K = 12.0e-6
DELTA_T_K = 40.0
SHAFT_D_M = 0.04
SHAFT_L_M = 1.0
SHAFT_T_NM = 200.0
COLUMN_D_M = 0.02
COLUMN_L_M = 2.0
CANTILEVER_L_M = 2.0
CANTILEVER_P_N = 12_000.0
COMBINED_AXIAL_N = 20_000.0
TRUSS_AREA_M2 = 500.0e-6
PAIR_DOWN_N = 10_000.0
PAIR_UP_N = 10_000.0
PAIR_DOWN_M = 2.0
PAIR_UP_M = 4.0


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


def shear_modulus_pa(modulus_pa=E_PA, nu=NU):
    """Isotropic shear modulus G = E / (2(1+nu)).

    The formula assumes a homogeneous isotropic linear solid. It is not a
    measured G for a particular steel.
    """
    if nu <= -1.0 or nu >= 0.5:
        raise ValueError("This isotropic formula needs Poisson's ratio between -1 and 1/2.")
    return modulus_pa / (2.0 * (1.0 + nu))


def circular_second_moment_m4(diameter_m):
    """I = pi d^4 / 64 about a diameter. The section is circular and uniform."""
    if diameter_m <= 0.0:
        raise ValueError("The diameter must be positive.")
    return math.pi * diameter_m**4 / 64.0


def polar_second_moment_m4(diameter_m):
    """J = pi d^4 / 32 for a circular cross-section about its centre."""
    if diameter_m <= 0.0:
        raise ValueError("The diameter must be positive.")
    return math.pi * diameter_m**4 / 32.0


def torsion_shear_pa(torque_n_m=SHAFT_T_NM, diameter_m=SHAFT_D_M):
    """Shear stress at the surface of a circular shaft, tau = T r / J.

    Saint-Venant's assumptions: prismatic circular shaft, torque about the
    axis, linear elastic, small twist, free to warp in the sense that a circle
    stays plane. Not for a rectangle, an I section, or a shaft with a keyway.
    """
    if torque_n_m < 0.0:
        raise ValueError("State the torque as a positive magnitude.")
    radius = diameter_m / 2.0
    return torque_n_m * radius / polar_second_moment_m4(diameter_m)


def twist_rad(torque_n_m=SHAFT_T_NM, length_m=SHAFT_L_M, diameter_m=SHAFT_D_M, modulus_pa=E_PA, nu=NU):
    """Angle of twist in radians, theta = T L / (G J), for the same circular shaft."""
    if length_m <= 0.0:
        raise ValueError("The length must be positive.")
    modulus = shear_modulus_pa(modulus_pa, nu)
    return torque_n_m * length_m / (modulus * polar_second_moment_m4(diameter_m))


def euler_load_n(length_m=COLUMN_L_M, diameter_m=COLUMN_D_M, modulus_pa=E_PA, effective_factor=1.0):
    """Ideal Euler load pi^2 E I / (K L)^2 for a circular pinned column when K = 1.

    The column is perfectly straight, the load is concentric, the material
    stays elastic, and there is no shear deformation. K depends on the ends:
    1 for pin-pin, 2 for fixed-free, 0.5 for the ideal fixed-fixed case.
    This load is not a design strength.
    """
    if length_m <= 0.0 or effective_factor <= 0.0:
        raise ValueError("Length and the effective-length factor must be positive.")
    kl = effective_factor * length_m
    return math.pi**2 * modulus_pa * circular_second_moment_m4(diameter_m) / (kl * kl)


def slenderness_ratio(length_m=COLUMN_L_M, diameter_m=COLUMN_D_M, effective_factor=1.0):
    """K L / r. For a circle, r = d/4, so the ratio is exact in ordinary arithmetic."""
    area = math.pi * diameter_m**2 / 4.0
    radius = math.sqrt(circular_second_moment_m4(diameter_m) / area)
    return effective_factor * length_m / radius


def lateral_strain(nu=NU):
    """Poisson effect for the axial bar: epsilon_lateral = -nu * epsilon_axial."""
    return -nu * axial_bar()["strain"]


def thermal_extension_m(delta_t_k=DELTA_T_K, length_m=BAR_L_M, alpha_per_k=ALPHA_PER_K):
    """Free thermal change of length, alpha * Delta T * L. The bar is not held."""
    return alpha_per_k * delta_t_k * length_m


def thermal_fixed_stress_pa(delta_t_k=DELTA_T_K, modulus_pa=E_PA, alpha_per_k=ALPHA_PER_K):
    """Stress when a uniform temperature change is fully prevented.

    Tension is positive. Heating a restrained bar produces compression.
    This is not added to the 40 kN mechanical case. The supports are different.
    """
    return -modulus_pa * alpha_per_k * delta_t_k


def cantilever_tip_down_m(load_n=CANTILEVER_P_N, length_m=CANTILEVER_L_M, modulus_pa=E_PA):
    """Tip displacement downward for a cantilever, P L^3 / (3 E I).

    Fixed at x = 0, downward point load at the free end. The rectangle is the
    classroom 50 mm by 200 mm section. Euler-Bernoulli, constant EI, small slope.
    """
    if length_m <= 0.0:
        raise ValueError("The length must be positive.")
    return load_n * length_m**3 / (3.0 * modulus_pa * second_moment_m4())


def deflection_up_m(x_m, load_n=BEAM_P_N, span_m=BEAM_L_M, place_m=BEAM_A_M, modulus_pa=E_PA):
    """Upward displacement. With v upward and sagging M positive, EI v'' = M.

    The downward displacement already stored by deflection_down_m is the
    negative of this value. Both describe the same curve.
    """
    return -deflection_down_m(x_m, load_n, span_m, place_m, modulus_pa)


def pair_reactions(span_m=BEAM_L_M):
    """Simply supported beam with 10 kN down at 2 m and 10 kN up at 4 m.

    Upward reactions are positive. Anticlockwise moments about the left pin
    are positive. The two loads are equal and opposite, so the reactions are
    equal and opposite as well.
    """
    if span_m <= 0.0:
        raise ValueError("The span must be positive.")
    right = (PAIR_DOWN_N * PAIR_DOWN_M - PAIR_UP_N * PAIR_UP_M) / span_m
    left = PAIR_DOWN_N - PAIR_UP_N - right
    return left, right


def pair_moment_n_m(x_m, span_m=BEAM_L_M):
    """Sagging moment positive, built from the left side of a cut."""
    if x_m < 0.0 or x_m > span_m:
        raise ValueError("x is outside the span.")
    left, _right = pair_reactions(span_m)
    moment = left * x_m
    if x_m > PAIR_DOWN_M:
        moment -= PAIR_DOWN_N * (x_m - PAIR_DOWN_M)
    if x_m > PAIR_UP_M:
        moment += PAIR_UP_N * (x_m - PAIR_UP_M)
    return moment


def contraflexure_m():
    """Station between the two loads where the sagging moment crosses zero."""
    left, _right = pair_reactions()
    denominator = PAIR_DOWN_N - left
    if denominator == 0.0:
        raise ValueError("The moment does not cross zero between the loads.")
    root = PAIR_DOWN_N * PAIR_DOWN_M / denominator
    if root <= PAIR_DOWN_M or root >= PAIR_UP_M:
        raise ValueError("The root is not between the two loads.")
    return root


def zero_force_pair_n(angle_rad=math.pi / 2.0):
    """Two members at a joint, no external load. Both forces are zero if they are not collinear.

    Member 1 lies on the x axis. Member 2 lies at angle_rad. The equilibrium
    matrix is triangular after that choice of axes.
    """
    sine = math.sin(angle_rad)
    cosine = math.cos(angle_rad)
    if abs(sine) < 1.0e-12:
        raise ValueError("Collinear members do not determine two forces from this joint alone.")
    second = 0.0 / sine
    first = -cosine * second
    return first, second


def collinear_third_n(chord_n):
    """Two collinear chord forces and one perpendicular member, with no joint load.

    Vertical equilibrium sets the perpendicular member to zero. The chord force
    passes through the joint unchanged.
    """
    third = 0.0
    residual_x = chord_n - chord_n + third * 0.0
    residual_y = third
    if abs(residual_x) > 1.0e-12 or abs(residual_y) > 1.0e-12:
        raise RuntimeError("The unloaded joint is not in equilibrium.")
    return third


def section_modulus_m3(width_m=WIDTH_M, depth_m=DEPTH_M):
    """Elastic section modulus I/c for bending about the centroidal axis."""
    return second_moment_m4(width_m, depth_m) / (depth_m / 2.0)


def combined_stress_pa(y_m, axial_n=COMBINED_AXIAL_N, moment_n_m=None):
    """Axial stress plus bending stress on the classroom rectangle.

    The axial force is a separate teaching load. The gravity beam does not
    carry this force. Tension is positive. y is positive upward.
    """
    if moment_n_m is None:
        moment_n_m = moment_point_n_m(BEAM_A_M)
    return axial_n / section_area_m2() + bending_stress_pa(moment_n_m, y_m)


def principal_stress_pa(normal_pa, shear_pa):
    """In-plane principal values when one normal stress and one shear stress act.

    The other normal stress is zero. This is an introduction, not a general
    Mohr circle for a three-dimensional state.
    """
    half = normal_pa / 2.0
    radius = math.sqrt(half * half + shear_pa * shear_pa)
    return half + radius, half - radius


def bar_strain_energy_j(force_n=BAR_N_N, area_m2=BAR_A_M2, length_m=BAR_L_M, modulus_pa=E_PA):
    """Elastic strain energy N^2 L / (2 A E), which is also P delta / 2."""
    bar = axial_bar(force_n, area_m2, length_m, modulus_pa)
    from_force = force_n**2 * length_m / (2.0 * area_m2 * modulus_pa)
    from_work = 0.5 * force_n * bar["extension_m"]
    if abs(from_force - from_work) > 1.0e-9:
        raise RuntimeError("The two strain-energy expressions disagree.")
    return from_work


def truss_apex_down_m(area_m2=TRUSS_AREA_M2, modulus_pa=E_PA):
    """Downward apex displacement from virtual work, sum N n L / (A E).

    Every member uses the same area. n is the member force for a unit downward
    load at the apex, obtained by dividing the real force by the real load.
    A positive result is downward.
    """
    if area_m2 <= 0.0:
        raise ValueError("The area must be positive.")
    forces = truss()
    n_rafter = forces["rafter_n"] / TRUSS_P_N
    n_chord = forces["chord_n"] / TRUSS_P_N
    stiffness = area_m2 * modulus_pa
    return (
        2.0 * forces["rafter_n"] * n_rafter * forces["length_m"]
        + forces["chord_n"] * n_chord * TRUSS_SPAN_M
    ) / stiffness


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
        "lateral_strain": lateral_strain(),
        "thermal_extension_mm": thermal_extension_m() * 1000.0,
        "thermal_fixed_stress_MPa": thermal_fixed_stress_pa() / 1.0e6,
        "shaft_shear_MPa": torsion_shear_pa() / 1.0e6,
        "shaft_twist_rad": twist_rad(),
        "polar_m4": polar_second_moment_m4(SHAFT_D_M),
        "euler_pinned_kN": euler_load_n() / 1000.0,
        "euler_free_kN": euler_load_n(effective_factor=2.0) / 1000.0,
        "slenderness_ratio": slenderness_ratio(),
        "cantilever_tip_mm": cantilever_tip_down_m() * 1000.0,
        "deflection_up_at_load_mm": deflection_up_m(BEAM_A_M) * 1000.0,
        "contraflexure_m": contraflexure_m(),
        "pair_left_kN": pair_reactions()[0] / 1000.0,
        "zero_force_kN": zero_force_pair_n()[1] / 1000.0,
        "collinear_third_kN": collinear_third_n(truss()["chord_n"]) / 1000.0,
        "section_modulus_m3": section_modulus_m3(),
        "combined_top_MPa": combined_stress_pa(DEPTH_M / 2.0) / 1.0e6,
        "combined_bottom_MPa": combined_stress_pa(-DEPTH_M / 2.0) / 1.0e6,
        "principal_max_MPa": principal_stress_pa(
            COMBINED_AXIAL_N / section_area_m2(),
            shear_stress_rectangle_pa(shear_point_n(1.0)),
        )[0] / 1.0e6,
        "principal_min_MPa": principal_stress_pa(
            COMBINED_AXIAL_N / section_area_m2(),
            shear_stress_rectangle_pa(shear_point_n(1.0)),
        )[1] / 1.0e6,
        "bar_energy_J": bar_strain_energy_j(),
        "truss_apex_mm": truss_apex_down_m() * 1000.0,
    }
