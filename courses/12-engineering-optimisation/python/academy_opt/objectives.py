"""Two objectives that are not scalar multiples of each other."""

from __future__ import annotations

from academy_opt.beam import carbon_kgco2e, peak_stress_MPa


def objective_vector(breadth_m: float, depth_m: float, live_N_per_m: float | None = None) -> tuple[float, float]:
    """Minimise A1-A3 beam carbon and minimise bending stress.

    Carbon grows with breadth times depth. Stress falls faster when depth
    grows than when breadth grows. A wide shallow beam can therefore be
    dominated by a narrower deeper beam of similar mass.
    """
    if live_N_per_m is None:
        return carbon_kgco2e(breadth_m, depth_m), peak_stress_MPa(breadth_m, depth_m)
    return (
        carbon_kgco2e(breadth_m, depth_m),
        peak_stress_MPa(breadth_m, depth_m, live_N_per_m),
    )
