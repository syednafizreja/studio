# Diagrid source map

Educational text CC BY 4.0.

Checkout inspected: `diagrid-seismic-opt`, branch main, commit 1f648409c1c8fdbcbcff52dff9a0b28097072113. The working tree was clean. This course did not modify it and did not rerun the campaign.

| Question | What the source supports | Where |
| --- | --- | --- |
| Expensive model | OpenSeesPy 3.8.0.0. Frame members use elasticBeamColumn. The fuse is a corotTruss with SelfCentering or Steel02. | `data/pareto_canopies.json` meta.solver; `src/diagrid_opt/solver_opensees.py` |
| Not the fuse | `niti_update` is used in `_constitutive_metadata` for a tangent and dissipation record. The frame builder does not call it. It is not a fibre section. | `src/diagrid_opt/optimize_nsga2.py`; `src/diagrid_opt/solver_opensees.py` |
| Design variables | Span 14 m to 28 m, rise ratio 0.08 to 0.22, divisions in {6, 8, 10, 12}, glulam depth 0.22 m to 0.48 m, NiTi fuse area 60 mm2 to 260 mm2. Branch spread is 0.17 times the span and is not free. | `src/diagrid_opt/dataset.py` `sample_lhs_designs`; `CanopyOptimizationProblem.decode` |
| Training data | 80 Latin-hypercube designs, seed 42, both fuse types. Static equilibrium must be below 1e-4. Seismic demand is 0.40 g, seed 101, and must converge 1800 of 1800 steps. | `src/diagrid_opt/dataset.py` |
| Objectives | Predicted total carbon intensity, mean only, and negative span. | `CanopyOptimizationProblem._evaluate` |
| Constraints | peak UCB at most 2 percent drift, and gravity UCB at most L/250. UCB is mean + 1.96 standard deviations. | same `_evaluate` |
| Gaussian process | ConstantKernel times Matern(nu=2.5) plus WhiteKernel. Features and targets are named in the artifact. | `src/diagrid_opt/surrogate_gp.py`; `data/gp_surrogate.json` |
| Validation | 4-fold GroupKFold by span quartile. Fold sizes 20, 20, 20, 20. Out-of-fold metrics are stored. Exported regressors used by the search are refit on all rows. | `data/gp_surrogate.json` validation.cv and fold_sizes |
| One weak model | NiTi absolute residual drift has a negative out-of-fold R2, -0.1542986705252969. A high carbon R2 does not repair it. Screening uses peak drift and gravity deflection, not residual drift. | `data/pareto_canopies.json` meta.gp_validation_by_case.niti |
| Uncertainty | Predictive standard deviation from the Gaussian process. The artifact key `ucb_95` is the code's label for mean + 1.96 standard deviations. That label is not a calibration proof. | `surrogate_gp.py`; pareto meta.gp_false_safe_rates |
| False-safe count | Pooled held-out count 160, actual unsafe 72, mean false-safe rate 0.05, UCB false-safe rate 0.0. Zero observed UCB false-safe rows is not zero risk. | pareto meta.gp_false_safe_rates |
| Search | NSGA2, population 60, generations 60, seed 42. Crossover and mutation are not recorded in that meta. | pareto meta.optimization |
| Verification of candidates | Exact OpenSees static and seismic checks. Stored certification: 8 attempted exact front points, 0 false-safe rejections, 4 accepted per fuse. | pareto meta.certification |
| Carbon | `assess_lifecycle_carbon` documents A1-A3 plus the specified single-event repair, then divides by shaded area. The optimiser minimises the predicted total intensity, not an A1-A3-only objective and not a whole-life total. Steel factor in that module is 1.55 kgCO2e/kg. | `src/diagrid_opt/carbon_lca.py` |

The course does not paste the eight certified geometries. They were not needed to teach the workflow, and a transcribed coordinate would still not be a rerun.

What the source does not support: a claim that the UCB is a calibrated 95 percent bound; a claim that one NSGA-II seed is the global Pareto front; a claim that the Gaussian process replaces OpenSees; a claim that the NiTi residual model is adequate because other targets score well.
