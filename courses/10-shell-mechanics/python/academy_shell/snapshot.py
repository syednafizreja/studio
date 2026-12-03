"""Numbers shared with js/shell.js. Analytical only. No CalculiX output."""

from .arch import IMPERFECT_DROP_M, RISE_M, converge_drop, load_at, newton_step, peak_load
from .geometry import RADIUS_M, cylinder_curvature, cylinder_fundamental, cylinder_normal, cylinder_point, edge_zone_m, sphere_curvature
from .mechanics import (
    E_PA,
    NU,
    THICKNESS_M,
    VESSEL_RADIUS_M,
    bending_stiffness,
    cylinder_axial_stress,
    cylinder_membrane,
    membrane_stiffness,
    plate_ncr,
    zoelly_pressure,
)
from .network import classroom_cable, classroom_tripod

# Published targets recorded by ShellBench validation/benchmarks.csv at e3a724f
# from MacNeal and Harder (1985), Table 5(a). Not a CalculiX result.
SCORDELIS_TARGET = 0.3024
SCORDELIS_DEEP = 0.3086
CANTILEVER_TIP_M = -0.001


def snapshot():
    """Flat dict of classroom numbers. Keys match the JavaScript twin."""
    curve = cylinder_curvature()
    form = cylinder_fundamental()
    sphere = sphere_curvature()
    crown = cylinder_point(0.0, 0.0)
    normal = cylinder_normal(0.0)
    vessel = cylinder_membrane()
    tripod = classroom_tripod()
    cable = classroom_cable()
    perfect, perfect_drop = peak_load()
    # A shallower stress-free arch. Its unstressed length is its own rise, not the taller arch.
    imperfect_rise = RISE_M - IMPERFECT_DROP_M
    imperfect, imperfect_drop = peak_load(imperfect_rise)
    start = 0.01
    first = newton_step(start, 1000.0)
    corrected = converge_drop(1000.0, start_m=start)
    return {
        "cyl_radius_m": RADIUS_M,
        "cyl_kappa1_1_per_m": curve["kappa_1_1_per_m"],
        "cyl_kappa2_1_per_m": curve["kappa_2_1_per_m"],
        "cyl_gaussian_1_per_m2": curve["gaussian_1_per_m2"],
        "cyl_mean_1_per_m": curve["mean_1_per_m"],
        "cyl_kappa_magnitude_1_per_m": curve["magnitude_1_per_m"],
        "cyl_first_g_m2": form["G"],
        "cyl_second_g_m": form["g"],
        "sph_gaussian_1_per_m2": sphere["gaussian_1_per_m2"],
        "sph_mean_1_per_m": sphere["mean_1_per_m"],
        "crown_z_m": crown[2],
        "crown_normal_z": normal[2],
        "edge_zone_m": edge_zone_m(RADIUS_M, THICKNESS_M),
        "bending_stiffness_nm": bending_stiffness(),
        "membrane_stiffness_n_per_m": membrane_stiffness(),
        "stiffness_ratio_m2": bending_stiffness() / membrane_stiffness(),
        "hoop_n_per_m": vessel["n_hoop_n_per_m"],
        "long_n_per_m": vessel["n_long_n_per_m"],
        "hoop_stress_pa": vessel["sigma_hoop_pa"],
        "long_stress_pa": vessel["sigma_long_pa"],
        "radial_membrane_m": vessel["radial_m"],
        "plate_ncr_n_per_m": plate_ncr(),
        "zoelly_pa": zoelly_pressure(),
        "cylinder_axial_pa": cylinder_axial_stress(),
        "tripod_x_m": tripod["x_m"],
        "tripod_y_m": tripod["y_m"],
        "tripod_z_m": tripod["z_m"],
        "tripod_residual_n": tripod["residual_n"],
        "cable_x_m": cable["left_x_m"],
        "cable_z_m": cable["left_z_m"],
        "cable_residual_n": cable["residual_n"],
        "arch_peak_n": perfect,
        "arch_peak_drop_m": perfect_drop,
        "arch_imperfect_peak_n": imperfect,
        "arch_imperfect_drop_m": imperfect_drop,
        "first_newton_drop_m": first,
        "first_newton_load_n": load_at(first),
        "newton_drop_m": corrected,
        "newton_load_n": load_at(corrected),
        "cantilever_tip_m": CANTILEVER_TIP_M,
        "scordelis_target": SCORDELIS_TARGET,
        "scordelis_deep": SCORDELIS_DEEP,
        "young_pa": E_PA,
        "poisson": NU,
        "vessel_radius_m": VESSEL_RADIUS_M,
    }
