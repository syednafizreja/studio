# Source note

Educational text CC BY 4.0. The package is MIT.

Read at commit 1f648409c1c8fdbcbcff52dff9a0b28097072113 of diagrid-seismic-opt. The working tree was clean. Nothing in that repository was modified.

Files read for the material pathways: `constitutive_sma.py`, `niti.py`, `thermodynamics.py`, `solver.py`, `diff_ident_sciml.py`, `src/diagrid_opt/solver_opensees.py`, `src/diagrid_opt/optimize_nsga2.py`, `data/diff_id_uncertainty.json`, `data/pareto_canopies.json` metadata, `docs/VALIDATION.md`, `docs/handoff.md`, `README.md`, and `paper/tables/tab2_niti_vs_steel.tex` as cited from the README.

Pathway A is OpenSees SelfCentering or Steel02. Pathway B is `niti_update`. `build_opensees_model` does not call `niti_update`. Metadata in the optimiser does. The educational package reimplements the branches and does not import `diagrid_opt`.

Gaps that remain: no temperature, no rate, no three-dimensional transformation, no coupon, no calibrated interval, and no structural element that calls the Python update. The stored bootstrap intervals miss the truth for three parameters. The educational flag and the return map diverge once bearing starts.
