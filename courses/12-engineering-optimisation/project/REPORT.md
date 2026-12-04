# Classroom beam study

Educational text CC BY 4.0. This file does not run on the Academy page.

The original model is a simply supported rectangular steel beam, span 6 m, classroom live load 40 kN/m plus self-weight. Carbon is A1-A3 fossil steel at 1.55 kgCO2e/kg for that beam only. The functional unit is one beam. This is not a whole-life result and not the diagrid inventory.

The design of experiments has 32 Latin hypercube rows, seed 12. Grouped validation uses depth quartiles. Fold sizes are [8, 8, 8, 8]. The held-out count for stress is 32.

Grouped out-of-fold R2 for stress is 0.910293. Random 4-fold R2 is 0.997415. These are not training scores. Empirical coverage of mu +/- 1.96 sigma on the grouped holdout is 0.781250. False-safe count at the 120 MPa classroom limit is 0. A zero count would still not be a proof of zero risk. This coverage is not treated as a calibrated 95 percent interval. Convergence warnings during the fits: 2. A warning means a hyperparameter sat near a bound or the optimiser stopped early. It is not deleted from this report.

NSGA-II minimises the surrogate means of carbon and stress. Population 16, 12 generations, seeds 7, 19 and 42. Crossover and mutation are whatever pymoo uses when the call does not set them. The pymoo problem has no inequality constraints. Feasibility is read from the analytical beam after the search. Each listed candidate is evaluated again on that beam. A non-dominated set from one seed is not the global Pareto front. The Gaussian process uses normalize_y because carbon and stress are not order-1. The returned standard deviation is in the original unit. The white-noise level is fixed at 1e-5 on the normalised target. That nugget is not a measured error.

The plot is project/carbon_stress.png. Grey points are the Latin hypercube beam evaluations. Cyan points are candidates that remained non-dominated after the beam re-evaluation.

This script does not start CalculiX or OpenSees. The analytical beam is the original model for this classroom. A B31 element would be a different model.

The browser pictures do not run this script, scikit-learn, or pymoo.
