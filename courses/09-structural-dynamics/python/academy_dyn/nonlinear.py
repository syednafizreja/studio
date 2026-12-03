"""A yielded spring that cannot carry an arbitrary static demand."""

from academy_dyn.constants import YIELD_FORCE_N


def static_plastic_check(demand=8000.0, yield_force=YIELD_FORCE_N):
    if abs(demand) <= yield_force:
        return {"status": "accepted", "residual_n": 0.0, "displacement_m": demand / 1.0e6}
    residual = demand - (yield_force if demand > 0.0 else -yield_force)
    return {
        "status": "refused",
        "residual_n": residual,
        "displacement_m": None,
        "reason": "The elastic-perfectly plastic spring cannot balance a force beyond yield.",
    }
