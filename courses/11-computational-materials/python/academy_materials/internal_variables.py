"""History that a strain value does not carry by itself."""

from __future__ import annotations

from dataclasses import dataclass

from .parameters import FlagParams, NiTiParams, PlasticParams
from .return_mapping import PlasticState
from .superelastic import niti_update


@dataclass(frozen=True)
class MaterialRecord:
    strain: float
    stress_MPa: float
    plastic_strain: float
    martensite: float


def same_strain_two_histories(params_plastic: PlasticParams, params_niti: NiTiParams) -> dict[str, float]:
    """At one total strain, two admissible internal states can give two stresses.

    The plastic comparison is elastic unloading after yield versus first loading.
    The NiTi comparison is z = 0 versus a previously transformed fraction, both
    evaluated at the same strain inside the elastic unload range.
    """

    from .return_mapping import plastic_update

    loaded, state, _ = plastic_update(0.002, PlasticState(), params_plastic)
    unloaded, _, _ = plastic_update(0.00125, state, params_plastic)
    fresh, _, _ = plastic_update(0.00125, PlasticState(), params_plastic)
    if abs(unloaded - fresh) <= 1e-9:
        raise RuntimeError("the plastic histories did not separate")

    transformed, z_star, _ = niti_update(0.02, 0.0, params_niti)
    held, _, _ = niti_update(0.012, z_star, params_niti)
    virgin, _, _ = niti_update(0.012, 0.0, params_niti)
    if abs(held - virgin) <= 1e-6:
        raise RuntimeError("the martensite histories did not separate")
    return {
        "plastic_gap_MPa": unloaded - fresh,
        "martensite_gap_MPa": held - virgin,
        "loaded_plastic_MPa": loaded,
        "loaded_martensite_MPa": transformed,
    }
