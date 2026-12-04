"""Dominance, and small NSGA-II searches on surrogate means.

The unconstrained problem passes no inequalities. The constrained problem
passes the analytical beam stress and deflection gaps. A non-dominated
set is not a feasible set, and neither is a code check.
"""

from __future__ import annotations

import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.core.problem import ElementwiseProblem
from pymoo.optimize import minimize

from academy_opt.beam import B_MAX_M, B_MIN_M, D_MAX_M, D_MIN_M
from academy_opt.classroom import pareto_count
from academy_opt.constraints import inequality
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


def _surrogate_objectives(model: ScaledPair, values) -> list[float]:
    prediction = model.predict(np.asarray(values, dtype=float))
    return [float(prediction["carbon_mean"][0]), float(prediction["stress_mean"][0])]


class SurrogateBeamProblem(ElementwiseProblem):
    """Search the GP means. The beam formulae are not called inside _evaluate."""

    def __init__(self, model: ScaledPair):
        self.model = model
        super().__init__(
            n_var=2,
            n_obj=2,
            n_ieq_constr=0,
            xl=np.array([B_MIN_M, D_MIN_M]),
            xu=np.array([B_MAX_M, D_MAX_M]),
        )

    def _evaluate(self, values, out, *args, **kwargs):
        out["F"] = _surrogate_objectives(self.model, values)


class ConstrainedSurrogateBeamProblem(ElementwiseProblem):
    """Surrogate objectives with the two classroom inequalities passed as G.

    g <= 0 is feasible in pymoo 0.6. g_stress is the analytical beam stress
    minus 120 MPa. g_deflection is the analytical beam deflection minus L/250.
    The surrogate mean is not the constraint value.
    """

    def __init__(self, model: ScaledPair):
        self.model = model
        super().__init__(
            n_var=2,
            n_obj=2,
            n_ieq_constr=2,
            xl=np.array([B_MIN_M, D_MIN_M]),
            xu=np.array([B_MAX_M, D_MAX_M]),
        )

    def _evaluate(self, values, out, *args, **kwargs):
        out["F"] = _surrogate_objectives(self.model, values)
        breadth = float(values[0])
        depth = float(values[1])
        stress_gap, deflection_gap = inequality(breadth, depth)
        out["G"] = [stress_gap, deflection_gap]


def _run(problem: ElementwiseProblem, seed: int, population: int, generations: int):
    algorithm = NSGA2(pop_size=int(population), eliminate_duplicates=True)
    result = minimize(
        problem,
        algorithm,
        termination=("n_gen", int(generations)),
        seed=int(seed),
        verbose=False,
    )
    if result.pop is None or len(result.pop) == 0:
        raise RuntimeError(f"NSGA-II seed {seed} returned no population")
    return result


def _front_arrays(result) -> tuple[np.ndarray, np.ndarray, np.ndarray | None]:
    """Designs and surrogate objectives from pymoo's returned optimum set."""
    if result.X is None or result.F is None:
        empty = np.empty((0, 2))
        return empty, empty, None
    designs = np.atleast_2d(np.asarray(result.X, dtype=float))
    points = np.atleast_2d(np.asarray(result.F, dtype=float))
    gaps = None if result.G is None else np.atleast_2d(np.asarray(result.G, dtype=float))
    return designs, points, gaps


def run_nsga(model: ScaledPair, seed: int, population: int = 16, generations: int = 12) -> dict[str, object]:
    """Unconstrained pymoo NSGA-II. No inequality is passed.

    The call does not pass a crossover or a mutation operator. The returned
    designs are non-dominated on the surrogate means only. A single seed is
    not the global Pareto front. Feasibility is not decided here.
    """
    problem = SurrogateBeamProblem(model)
    if problem.n_ieq_constr != 0:
        raise RuntimeError("the unconstrained comparison must pass no inequalities")
    result = _run(problem, seed, population, generations)
    designs, points, _gaps = _front_arrays(result)
    if len(designs) == 0:
        raise RuntimeError(f"NSGA-II seed {seed} returned no unconstrained candidates")
    front = nondominated([(float(row[0]), float(row[1])) for row in points])
    return {
        "seed": int(seed),
        "population": int(population),
        "generations": int(generations),
        "n_ieq_constr": 0,
        "constraints_passed_to_pymoo": False,
        "designs": designs[front].tolist(),
        "surrogate_objectives": points[front].tolist(),
        "pymoo_G": None,
    }


def run_constrained_nsga(
    model: ScaledPair, seed: int, population: int = 16, generations: int = 12
) -> dict[str, object]:
    """NSGA-II with the two classroom inequalities passed to pymoo.

    Objectives stay the surrogate means. pymoo's returned set is its optimum
    for that constrained problem, which can be the least-infeasible member
    when the final population has no feasible design. This function does not
    rename that member as feasible. The caller re-evaluates the beam.
    """
    problem = ConstrainedSurrogateBeamProblem(model)
    if problem.n_ieq_constr != 2:
        raise RuntimeError("the constrained example must pass two inequalities")
    result = _run(problem, seed, population, generations)
    feasible_flags = np.asarray(result.pop.get("feas"), dtype=bool).reshape(-1)
    designs, points, gaps = _front_arrays(result)
    if len(designs) and gaps is None:
        raise RuntimeError(f"constrained NSGA-II seed {seed} returned designs without G")
    return {
        "seed": int(seed),
        "population": int(population),
        "generations": int(generations),
        "n_ieq_constr": 2,
        "constraints_passed_to_pymoo": True,
        "population_count": int(len(feasible_flags)),
        "population_infeasible_count": int(np.count_nonzero(~feasible_flags)),
        "designs": designs.tolist(),
        "surrogate_objectives": points.tolist(),
        "pymoo_G": None if gaps is None else gaps.tolist(),
    }


def split_beam_fronts(rows: list[dict]) -> dict[str, object]:
    """Separate beam-objective dominance from classroom feasibility.

    reevaluated_nondominated may contain an infeasible design. That set is
    not a feasible front. feasible_nondominated keeps only rows that pass
    both classroom constraints, then sorts that subset. An infeasible point
    that dominates a feasible point on the objectives does not enter it.
    """
    objectives = [(float(row["beam_carbon_kgco2e"]), float(row["beam_stress_MPa"])) for row in rows]
    reevaluated = [rows[index] for index in nondominated(objectives)] if rows else []
    feasible_rows = [
        row
        for row in rows
        if row["stress_feasible_on_beam"] and row["deflection_feasible_on_beam"]
    ]
    feasible_objectives = [
        (float(row["beam_carbon_kgco2e"]), float(row["beam_stress_MPa"])) for row in feasible_rows
    ]
    feasible = (
        [feasible_rows[index] for index in nondominated(feasible_objectives)] if feasible_rows else []
    )
    infeasible = [
        row
        for row in reevaluated
        if not (row["stress_feasible_on_beam"] and row["deflection_feasible_on_beam"])
    ]
    return {
        "reevaluated_nondominated": reevaluated,
        "feasible_nondominated": feasible,
        "infeasible_candidate_count": len(infeasible),
    }
