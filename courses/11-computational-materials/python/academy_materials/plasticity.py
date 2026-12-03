"""Bilinear elastoplasticity is the one-dimensional return map."""

from .parameters import PlasticParams
from .return_mapping import PlasticState, plastic_update, yield_function

__all__ = ["PlasticParams", "PlasticState", "plastic_update", "yield_function"]
