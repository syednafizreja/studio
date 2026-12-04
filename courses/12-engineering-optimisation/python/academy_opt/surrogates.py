"""Gaussian-process fits for the classroom beam. Not a browser model."""

from __future__ import annotations

import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import ConstantKernel, Matern, WhiteKernel
from sklearn.preprocessing import StandardScaler

from academy_opt.classroom import teaching_gp


def teaching_prediction(query_m: float) -> dict[str, float]:
    """The squared-exponential classroom GP. The browser repeats this one."""
    return teaching_gp(query_m)


def matern_regressor(seed: int) -> GaussianProcessRegressor:
    """Matern 5/2 with a white-noise term. Hyperparameters start fixed.

    n_restarts_optimizer is 2. One start left the constant term on its bound.
    normalize_y is true because carbon is thousands of kgCO2e and stress is
    hundreds of MPa. Returned means and standard deviations are in the original
    units. The white-noise level is fixed. The beam formula has no observation
    noise, so an estimated noise term falls to its lower bound. The fixed level
    is a numerical nugget on the normalised target, not a measured error.
    The caller standardises the inputs.
    """
    kernel = ConstantKernel(1.0, (1e-2, 1e4)) * Matern(
        length_scale=np.ones(2),
        length_scale_bounds=(1e-2, 1e2),
        nu=2.5,
    ) + WhiteKernel(noise_level=1e-5, noise_level_bounds="fixed")
    return GaussianProcessRegressor(
        kernel=kernel,
        alpha=1e-10,
        normalize_y=True,
        random_state=int(seed),
        n_restarts_optimizer=2,
    )


class ScaledPair:
    """Two independent GPs, one for carbon and one for stress, on scaled inputs."""

    def __init__(self, features: np.ndarray, carbon: np.ndarray, stress: np.ndarray, seed: int = 0):
        self.scaler = StandardScaler().fit(features)
        scaled = self.scaler.transform(features)
        self.carbon = matern_regressor(seed)
        self.stress = matern_regressor(seed + 1)
        self.carbon.fit(scaled, carbon)
        self.stress.fit(scaled, stress)

    def predict(self, features: np.ndarray) -> dict[str, np.ndarray]:
        values = np.asarray(features, dtype=float)
        if values.ndim == 1:
            values = values.reshape(1, -1)
        scaled = self.scaler.transform(values)
        carbon_mean, carbon_std = self.carbon.predict(scaled, return_std=True)
        stress_mean, stress_std = self.stress.predict(scaled, return_std=True)
        return {
            "carbon_mean": carbon_mean,
            "carbon_std": carbon_std,
            "stress_mean": stress_mean,
            "stress_std": stress_std,
        }
