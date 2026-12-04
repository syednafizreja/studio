# Source note

Educational text CC BY 4.0. The package is MIT.

Read at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113 of diagrid-seismic-opt, branch main. The working tree was clean. Nothing in that repository was modified, and its campaign was not rerun.

Files read for the optimisation pathway include `src/diagrid_opt/dataset.py`, `surrogate_gp.py`, `optimize_nsga2.py`, `solver_opensees.py`, `carbon_lca.py`, `data/gp_surrogate.json`, and `data/pareto_canopies.json`.

The expensive model is an OpenSees elastic-beam frame with a corotational truss fuse. `niti_update` is called from `_constitutive_metadata` inside the optimiser file, as a constitutive tangent and dissipation record. `solver_opensees.py` does not call it. The educational beam does not import `diagrid_opt`.

The trace is `verification/SOURCE_MAP.md`. A claim with no file in that map is not a course result.
