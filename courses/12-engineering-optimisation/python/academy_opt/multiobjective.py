"""Dominance, and a small NSGA-II search on surrogate means."""

from __future__ import annotations

import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize

from academy_opt.beam import B_MAX_M, B_MIN_M, D_MAX_M, D_MIN_M
from academy_opt.classroom import pareto_count
from academy_opt.surrogates import ScaledPair


def dominates(left: tuple[float, float], right: tuple[float, float]) -> bool:
    """Minimisation. left dominates right when it is no worse and better in one."""
    return (left[0] <= right[0] and left[1] <= right[1]) and (left[0] < right[0] or left[1] < right[1])


def nondominated(points: list[tuple[float, float]]) -> list[int]:
    kept = []
    for index, point in enumerate(points):
        if any(dominates(other, point) for other_index, other in enumerate(points) if other_index != index):
            continue
        kept.append(index)
    return kept


def grid_nondominated_count() -> int:
    return pareto_count()


class SurrogateBeamProblem(ElementwiseProblem):
    """Search the GP means. The beam formulae are not called inside _evaluate."""

    def __init__(self, model: ScaledPair):
        self.model = model
        super().__init__(
            n_var=2,
            n_obj=2,
            xl=np.array([B_MIN_M, D_MIN_M]),
            xu=np.array([B_MAX_M, D_MAX_M]),
        )

    def _evaluate(self, values, out, *args, **kwargs):
        prediction = self.model.predict(np.asarray(values, dtype=float))
        out["F"] = [float(prediction["carbon_mean"][0]), float(prediction["stress_mean"][0])]


def run_nsga(model: ScaledPair, seed: int, population: int = 16, generations: int = 12) -> dict[str, object]:
    """One pymoo NSGA-II run. Defaults are the library defaults for crossover and mutation.

    The call does not pass a crossover or a mutation operator. A single seed
    is not evidence that the returned set is the global Pareto front.
    """
    algorithm = NSGA2(pop_size=int(population), eliminate_duplicates=True)
    result = minimize(
        SurrogateBeamProblem(model),
        algorithm,
        termination=("n_gen", int(generations)),
        seed=int(seed),
        verbose=False,
    )
    if result.X is None or result.F is None:
        raise RuntimeError(f"NSGA-II seed {seed} returned no population")
    points = np.atleast_2d(np.asarray(result.F, dtype=float))
    designs = np.atleast_2d(np.asarray(result.X, dtype=float))
    front = nondominated([(float(row[0]), float(row[1])) for row in points])
    return {
        "seed": int(seed),
        "population": int(population),
        "generations": int(generations),
        "designs": designs[front].tolist(),
        "surrogate_objectives": points[front].tolist(),
    }
