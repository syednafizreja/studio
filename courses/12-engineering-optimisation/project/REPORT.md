# Classroom beam study

Educational text CC BY 4.0. This file does not run on the Academy page.

The original model is a simply supported rectangular steel beam, span 6 m, classroom live load 40 kN/m plus self-weight. Carbon is A1-A3 fossil steel at 1.55 kgCO2e/kg for that beam only. The functional unit is one beam. This is not a whole-life result and not the diagrid inventory.

The design of experiments has 32 Latin hypercube rows, seed 12. Grouped validation uses depth quartiles. Fold sizes are [8, 8, 8, 8]. The held-out count for stress is 32.

Grouped out-of-fold R2 for stress is 0.910293. Random 4-fold R2 is 0.997415. These are not training scores. Empirical coverage of mu +/- 1.96 sigma on the grouped holdout is 0.781250. False-safe count at the 120 MPa classroom limit is 0. A zero count would still not be a proof of zero risk. This coverage is not treated as a calibrated 95 percent interval. Convergence warnings during the fits: 2. A warning means a hyperparameter sat near a bound or the optimiser stopped early. It is not deleted from this report.

Two NSGA-II searches share the surrogate means of carbon and stress. Population 16, 12 generations, seeds 7, 19 and 42. Crossover and mutation are whatever pymoo uses when the call does not set them. A non-dominated set from one seed is not the global Pareto front. The Gaussian process uses normalize_y because carbon and stress are not order-1. The returned standard deviation is in the original unit. The white-noise level is fixed at 1e-5 on the normalised target. That nugget is not a measured error.

The unconstrained problem passes no inequality constraints. Every returned candidate is re-evaluated on the analytical beam. Non-dominated sorting on beam carbon and beam stress keeps candidates that fail 120 MPa or L/250. That set is a re-evaluated non-dominated candidate set, not a feasible Pareto front. Summed over the three seeds, it has 48 candidates, of which 25 fail at least one classroom constraint. The feasible non-dominated subset, formed by discarding infeasible candidates before sorting, has 23 candidates. An infeasible candidate is not a verified feasible design. Surrogate carbon and surrogate stress are stored beside the beam values and are not substituted for them.

The constrained problem passes n_ieq_constr = 2 into pymoo. g_stress is the analytical beam stress in MPa minus 120. g_deflection is the analytical beam deflection in metres minus L/250. Feasible means both g values are at most 0. The objectives remain the surrogate means, so the constraint is not a surrogate stress. Every candidate pymoo returns is evaluated again with response() and inequality(). Summed over the three seeds, the final populations contain 0 infeasible members. The returned sets contain 48 candidates, of which 0 fail the independent beam check. The feasible non-dominated set from the constrained search has 48 candidates. Objective dominance and constraint feasibility are different tests. The beam is not a code-compliant design.

The plot is project/carbon_stress.png. Filled grey circles are the Latin hypercube beam evaluations. Sand crosses are unconstrained re-evaluated candidates that are non-dominated on the beam objectives and infeasible. Open circles are the feasible members of that unconstrained set. Cyan circles are the feasible non-dominated candidates from the constrained search. The sand line is the 120 MPa classroom stress limit, not a code allowable.

This script does not start CalculiX or OpenSees. The analytical beam is the original model for this classroom. A B31 element would be a different model.

The browser pictures do not run this script, scikit-learn, or pymoo.
