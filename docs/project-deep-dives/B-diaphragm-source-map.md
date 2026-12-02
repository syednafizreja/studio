# Project B source map

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

Evidence mark: Source-verified, except sentences marked Educational.
Checkout: `C:\Users\ASUS\diaphragm-rom-seismic`, branch `main`, commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911` (2026-12-01, "Draw the README as three living SVG boards"). `origin/main` is the same commit. The working tree is clean apart from two untracked logs, `results/nltha_matrix_retry.log` and `results/nltha_matrix_run.log`. Those logs were read on 2026-12-02 and must not be committed. The run log ends at 500 of 605 converged and an error-law `R^2` of 0.4280 on 37 points. The retry log ends at 577 of 605 and an error-law `R^2` of 0.6844, RMSE 12.872, on 44 points. The journal and `error_law_fit.json` are later: 588 of 605, and `R^2` 0.71535230005656 on 44 points. The log tails are history.

The copy at `C:\Users\ASUS\ComputationalEngineering\diaphragm-rom-seismic` is the same remote at `7b4f892`. Do not teach from it.

Solvers were not executed. `error_law.fit()` was not called, because that function writes `results/error_law_fit.json`. A read-only classification of `results/nltha_matrix_journal.csv` was run on 2026-12-02: 605 rows, 17 with `converged` not true.

## What the repository actually contains

Three models sit side by side. They are not one analysis.

| Layer | What the code builds | What it does not build |
| --- | --- | --- |
| Continuum cell | CalculiX `S8R` shell of a bay, linear static, in `partA_mechanics/plate_fe.py` | Geometric stiffness, cracking, or a whole building |
| Reduced diaphragm | Timoshenko beam and an X-strut grid in `partA_mechanics/reduced.py` | A new shell mesh inside the time history |
| Wall-frame matrix | OpenSeesPy fishbone in `partC_building/wall_frame_nltha.py`, with `K_d` multiplied by a factor | The three-frame ShellBench anchor |

A fourth model, `rc_frame_nonlinear.py`, is the ShellBench anchor used by the coupling sweep. Spans 7.2, 6.6 and 7.2 m. Storeys 4.55, 3.6, 3.6 and 3.6 m. C40. `Concrete02`. `forceBeamColumn` with five Lobatto points. It is not the 605-run wall-frame.

`partD_optimise` and `explorer` are absent. Whole-building carbon is ShellBench.

## Directory, as used

| Path | Role | Inspection |
| --- | --- | --- |
| `partA_mechanics/reduced.py` | `timoshenko_midspan`, `kd_timoshenko`, `calibrate_panel`, `xstrut_deep_beam`, `beam_on_springs` | Read through `displacement_excess` |
| `partA_mechanics/plate_fe.py` | Q8 grid, `*ELEMENT, TYPE=S8R`, `membrane_stiffness`, `deep_beam`, `sinusoid_bay`, `shell_membrane_stiffness` | Read from `grid_q8` through `shell_membrane_stiffness`. `run_ccx` internals before the deck writer were not the focus |
| `partB_generator/` | Layouts: smooth, cross, diagonal, stress-line ribs | Function names only. Bodies not line-read |
| `partC_building/diaphragm_audit.py` | Reads printed deflections and writes the audit CSV | Constants, `_kd`, and the function list. Row builders after `_comparison` not line-read |
| `partC_building/rc_frame_nonlinear.py` | Anchor frame, `mander`, gravity, pushover, cycles | Through `mander` and the function list. Pushover body after `_lateral_pattern` not line-read in this pass |
| `partC_building/coupling_regime.py` | `alpha = K_d/K_f` sweep. Factors `K_XSTRUT`, `K_WLOCK` | Header, factor constants, `_cross`, and the whole of `alpha_crit_from_rows` |
| `partC_building/ground_motions.py` | Eleven ESM records, Nigam–Jennings spectrum, EC8 Type 1 soil B, scale factors | Module docstring, `ec8_se`, and the function list through `select_and_scale`. Suite assembly after `_suite_factor` not line-read to the end |
| `partC_building/wall_frame_nltha.py` | Seven archetypes, fibres, hinges, HHT, EDPs | Materials, fibres, hinge length, `FACTORS`, `run_nltha`, `_one_step`, `_history_edps`, Rayleigh |
| `partC_building/error_law.py` | Four closed-form scores. No free coefficient | Scoring functions through `fit()` |
| `partC_building/run_nltha_matrix.py` | 605 keys, resume, 180 s cap, summaries, percent errors | `_done_keys`, timeout, the column that copies `peak_column_isd` into `peak_midspan_drift`, `_write_errors` |
| `partE_validation/check_nltha_engine.py` | Short engine check. Does not rerun 605 analyses | Function list and the smoke path described in the dossier |
| Other `partE_validation/check_*.py` | Printed-record locks | Names only |
| `scripts/make_paper_figures.py`, `make_paper_tables.py`, `make_figures.py`, `make_readme_boards.py` | Figures and the facts lock writer | Function names only |
| `paper/audit/FACTS.md`, `paper/main.tex` | Manuscript numbers | Convergence paragraphs and the facts line "Runs: 605. Converged: 588." The PDF was not opened |
| `LOG.md`, `docs/handoff.md`, `docs/decisions.md` | History of 444, 577, and 588 | The count paragraphs. These files still contain the old numbers as history |

## Wall-frame functions that do the work

OpenSees units in this file are kN, m, s. Accelerations on disk are in g. The path factor is 9.81.

| Function | What it decides |
| --- | --- |
| `archetypes` | `bare_3s` and `dual_L{2,3,4}_{3,6}s`. Bay 6.0 m. Width 18.0 m. Storey 3.3 m. Walls on the short ends only |
| `FACTORS` | `rigid` infinite, `s8r_uncracked` 1, `s8r_cracked` 0.5, `rom_xstrut` = `K_XSTRUT`, `rom_wlock` = `K_WLOCK`. Cracked ROM factors exist and are not in the 605-key plan |
| `kd_variant` | `factor * kd_timoshenko(...)`. Infinite for rigid |
| `column_fibers`, `wall_fibers` | 6 by 6 column grid. Wall web 16 by 4, law forced to `cover`. Boundaries 600 mm, confined cells tagged `wallcore` |
| `_concrete_law` | `Concrete01` envelope. Cover `fpc = -30e3` kN/m², `epsc0 = -0.002`, `fpcu = -6e3`, `epsU = -0.005`. Core uses Mander peak and `eps_cu = 0.004 + 1.4 rho_s (fyh/fcc) * 0.10` |
| `plastic_hinge_length` | `Lv/30 + 0.2 h + 0.11 db fy / sqrt(fc)`, fy and fc in MPa. Marked author-to-confirm against EN 1998-3 (A.9) |
| `build` | Fishbone. Vertical members `dispBeamColumn`, P-delta. Diaphragm `elasticTimoshenkoBeam` or `equalDOF`. Upper wall storeys have no fibre hinge |
| `gravity` | 10 steps, then `loadConst` |
| `rayleigh_committed` | 5% at T1 and T3, mass and committed stiffness: `ops.rayleigh(a_m, 0, 0, b_k)` |
| `run_nltha` | HHT argument 0.9. Batches of 10 steps at 0.02 s with `NewtonLineSearch` bisection and `NormDispIncr` 1e-6. Fallback `_one_step` never looser than 1e-5. Substep floor `dt/256`. System `UmfPack` |
| `_history_edps` | `peak_column_isd` is the centre-line interstorey drift ratio. `peak_diaphragm_drift_m` is the in-plane offset of mid-span from the wall chord, in metres |

`run_nltha_matrix.py` writes `peak_midspan_drift` from `peak_column_isd`. The error law then scores `edp == "midspan_drift"`. That name is the centre-line drift ratio, not `peak_diaphragm_drift_m`.

## Error-law functions

`error_law.py` does not fit a slope or an intercept. `fit()` scores four predictors against the 44 in-sample medians in `nltha_rom_errors.csv` where `reference` is `s8r_uncracked` and `edp` is `midspan_drift`. It keeps the highest `R^2`.

| Function | Formula in the file |
| --- | --- |
| `_transmissibility` | Steady-state amplitude ratio of a 5% oscillator |
| `appendage_error` | Percent change when `Td/Tw` is divided by `sqrt(s)`. Rigid ratio goes to 0 |
| `_rho_cqc` | Der Kiureghian `rho` at `zeta = 0.05` |
| `_cqc_midspan` | Two-mass eigenproblem, participation, `Sd = Sa * 9.81 / omega^2`, CQC of the mid-span coordinate |
| `two_dof_error` | Percent error against scale 1. `mu` lengthens `Tw` by `sqrt(mu)`, divides `rho` by `sqrt(mu)`, and multiplies `alpha` by `mu`. `K_d` is not divided by `mu` |
| `_ductility_table` | `mu = max(1, median of max(wall steel, column steel) / 0.0025)` on converged uncracked rows of the same matrix |
| `_r2` | `1 - SS_res/SS_tot`, RMSE `sqrt(mean square residual)` |

Stored scores in `results/error_law_fit.json`, not recomputed here: appendage `R^2` −33.60497229330412, RMSE 125.957; `two_dof` 0.5820184473962993 and 13.843064991718975; `two_dof_code` 0.4855607163979989 and 15.358; `two_dof_ductility` 0.71535230005656 and 11.423719738844271, max absolute residual 36.279, `n = 44`. Chosen name: `two_dof_ductility`.

## Ground motions

`data/ground_motions/records_metadata.csv` is the record table that was read. Natural PGA 0.201742 g to 0.531720 g. Design scales at 0.25 g from 0.811454 to 2.245325. Each 0.35 g factor is 1.40 times the 0.25 g factor. The module docstring says the Engineering Strong-Motion database cites CC BY 4.0, and a waveform is archived only when its ASC header is an open CC-BY licence. The eleven matched sidecars on this disk name the record licence as CC-BY 3.0 IT. Those are different sentences. Original units in the sidecars are cm/s², converted by `accel_cm/981`. Every matched sidecar stores processing as `manual (Paolucci et al., 2011)`. Component codes in the matched set are HGE, HNN, HGN, and HNE. All eleven stored series use `dt = 0.005` s and start at 0. Durations from `dt * (n - 1)` are 49.995, 39.945, 99.995, 73.855, 78.835, 44.995, 69.995, 52.935, 57.800, 40.190, and 35.040 s for records 1 to 11. The original ASC text is not in git. The stored `raw/` and `scaled/` files are two-line comment series plus samples. `data/ground_motions/candidates/` is gitignored. A fresh clone does not contain the sidecars. `gm_spectrum_check.json` stores `passed` true, `c_suite = 1.1956596614672619`, and a minimum mean-spectrum ratio of 0.9. This pass did not recompute those spectra. `harmonic_benchmark` is a separate sine pulse used as a solver check. `ground_motions.py` does not synthesise the eleven records.

Spectrum code: `ec8_se` with `S_SOIL = 1.2`, `TB = 0.15`, `TC = 0.50`, `TD = 2.0`, `AG_DESIGN = 0.25`. Plateau `ag * S * eta * 2.5`. At 5% and 0.25 g that plateau is 0.75 g. The docstring names EN 1998-1:2004 clause 3.2.3.1.2 and says the author must confirm it against the code PDF. Do not quote the clause as verified.

## Result files that hold the claims

| File | Claim it supports |
| --- | --- |
| `results/nltha_matrix_journal.csv` | 605 rows, 588 converged, the 17 failures below |
| `results/nltha_matrix_full.csv` | Same convergence split. Ductility strains for `mu` |
| `results/nltha_coverage.json` | `n_runs` 605, `n_converged` 588. MCE limited to four archetypes |
| `results/nltha_summary_by_archetype.csv` | Sums 605 and 588 |
| `results/error_law_fit.json` | The four scores. Thresholds are the elastic two-DOF curve at the median alpha, not roots of the ductility curve |
| `results/archetype_modal.csv` | `alpha`, `Tw`, `Td/Tw`, `Kd`, `Kw` by archetype |
| `results/coupling_threshold.json` | Anchors, `alpha_crit`, `alpha_floor`, current factors |
| `results/diaphragm_stiffness_audit.csv` | Printed stiffness comparison. Not re-opened in the documentation pass. The README and `docs/decisions.md` supply the millimetre prints used below |
| `results/archive/nltha_matrix_journal_p3_2a.csv` | Gitignored local archive, 444 converged of 605. Not in a fresh clone |

## The 17 failures, journal rows

Read-only, 2026-12-02. Intensity, archetype, `gm_id`, model, stored test, unbalance, substeps.

| ag | Archetype | gm | Model | Stored test | Unbalance | Substeps |
| --- | --- | --- | --- | --- | --- | --- |
| 0.25 | dual_L3_3s | 4 | s8r_uncracked | NormDispIncr 1e-5 | 9.714e-6 | 46 |
| 0.25 | dual_L3_6s | 4 | rom_xstrut | NormDispIncr 1e-6 | 8.575e-7 | 9 |
| 0.25 | dual_L3_6s | 4 | s8r_uncracked | NormDispIncr 1e-6 | 9.837e-7 | 9 |
| 0.25 | dual_L4_3s | 9 | s8r_cracked | NormDispIncr 1e-6 | 1.000e-6 | 9 |
| 0.35 | bare_3s | 1 | s8r_uncracked | NormDispIncr 1e-6 | 8.179e-7 | 13 |
| 0.35 | dual_L2_3s | 1 | rom_xstrut | timeout 180s | empty | empty |
| 0.35 | dual_L2_3s | 1 | s8r_cracked | NormDispIncr 1e-5 | 1.008e-6 | 9 |
| 0.35 | dual_L2_3s | 11 | s8r_uncracked | NormDispIncr 1e-5 | 9.867e-6 | 47 |
| 0.35 | dual_L4_3s | 1 | s8r_cracked | NormDispIncr 1e-5 | 8.930e-7 | 9 |
| 0.35 | dual_L4_3s | 4 | s8r_cracked | NormDispIncr 1e-5 | 9.346e-7 | 9 |
| 0.35 | dual_L4_3s | 4 | s8r_uncracked | NormDispIncr 1e-5 | 8.608e-6 | 37 |
| 0.35 | dual_L4_3s | 5 | s8r_cracked | NormDispIncr 1e-6 | 8.638e-7 | 9 |
| 0.35 | dual_L4_6s | 1 | rom_xstrut | NormDispIncr 1e-5 | 1.708e-6 | 13 |
| 0.35 | dual_L4_6s | 1 | s8r_cracked | timeout 180s | empty | empty |
| 0.35 | dual_L4_6s | 2 | rom_xstrut | NormDispIncr 1e-6 | 8.773e-7 | 9 |
| 0.35 | dual_L4_6s | 2 | s8r_cracked | NormDispIncr 1e-5 | 8.362e-7 | 9 |
| 0.35 | dual_L4_6s | 2 | s8r_uncracked | NormDispIncr 1e-6 | 9.353e-7 | 9 |

By test: `NormDispIncr 1e-5` eight, `NormDispIncr 1e-6` seven, `timeout 180s` two. By model: cracked 7, uncracked 6, X-strut 4, rigid 0, w-lock 0. By intensity: 13 at 0.35 g, 4 at 0.25 g. No `dual_L2_6s` failure.

The stored test name is `loosest` in `run_nltha`: the loosest test that accepted a step. A row labelled `NormDispIncr 1e-6` did not finish the record. It is not a completed history that happened to use that tolerance. A timeout is the 180 s process cap in `run_nltha_matrix.py`. The child is killed, so the unbalance cell is empty.

## Convergence chronology

Same 605 keys. Not two studies.

| Stage | Count | Where it still lives |
| --- | --- | --- |
| Incomplete resume | 444 of 605. Two missing MCE rows had timed out at 120 s | `docs/decisions.md`. Gitignored `results/archive/nltha_matrix_journal_p3_2a.csv` on this disk only |
| First full journal after retry | 577 of 605. First pass 500, then a retry. Failures then: 18 at 1e-5, 5 at 1e-6, 5 at 180 s. Factors were still the old signs | `LOG.md` and an older `docs/handoff.md` paragraph. The 577-row CSV is not on disk. Site CV commit `751256d` copied 577. The four Research CV PDFs do not contain 577, 588, or 605 |
| Factor correction | Kept 363 rigid, uncracked, and cracked rows. Reran 242 X-strut and w-lock rows at 0.88699471 and 2.39952438. Journal 588 of 605 | Current journal, full CSV, coverage JSON, `paper/main.tex`, `FACTS.md`, README lead, site `cv.astro` at `849b4fa` |

588/605 is 97.19% to two decimals. 577/605 is 95.37%. Teach 588. Mention 577 only as the previous journal. Do not edit the research history files to hide 577. An older coupling sentence in `docs/decisions.md` still says springs 1.1274 and 0.4825. That sentence is history. The current constants are `K_XSTRUT = 0.88699471` and `K_WLOCK = 2.39952438`.

The X-strut factor is the ratio of deflections `0.11915/0.13433` on the 0.50 m panel, so the truss is softer. It is not 1.1274. The w-lock building factor is `0.02018/0.00841` on the 0.60 m shell. The printed −51.75% is `0.00841/0.01743` against the Timoshenko beam, which is a different comparison.

## Read in the readiness pass

Still without running a solver, and without calling `fit()` or `write_audit`.

- `alpha_crit_from_rows` through the falling and rising log-crossings. The sweep is the three-frame anchor.
- `diaphragm_audit.py` comparison builders. They read printed CalculiX files. `write_audit` would overwrite the CSV and was not called.
- `check_nltha_engine.py`. It would run OpenSees for a stiffness order, a harmonic spectrum, the suite summary, a two-degree check, yield, a static lateral, and 22 smoke rows. It was not executed.
- `check_suite.py` remains a printed-record and link check. It was not executed in this pass.
- `partB_generator/reproduce_bay.py` checks the recorded 21 by 21 bay and rise 0.60 m against `vault_rib.txt` and does not rewrite it. `stress_rib.py` traces principal-stress ribs. The field, axes, spacing, and width stay author-to-confirm. Mesh files were not opened. Decorative figure scripts were not line-read.
- The anchor pushover after `_lateral_pattern` in `rc_frame_nonlinear.py`. It is a `Concrete02` three-frame model. It is not a row of the 605. The handoff statement that the ±1.5% reversal did not finish, and that ±2.0% was not run, remains a handoff statement.
- Journal keys against the planner in `run_nltha_matrix.py`. `MODELS` is rigid, `s8r_uncracked`, `s8r_cracked`, `rom_xstrut`, `rom_wlock`. `BOUNDING` is `bare_3s`, `dual_L2_3s`, `dual_L4_3s`, `dual_L4_6s`. `_plan` sets `use_full = False`, so 0.35 g is those four archetypes. The journal has 605 unique keys, 588 converged, 17 failed, and no missing or extra key against that product.
- The 44 error-law points, the ground-motion hashes and sidecars, and the two untracked logs. The logs stay untracked.

## Not read, and missing from a fresh clone

- Original ASC waveform text. The stored series and the local sidecars were read. The sidecars are gitignored.
- `paper/main.pdf` and the body of `docs/preprint_v1.md` beyond a search that found no 577.
- Mesh files behind the bay record.
- Figure-script bodies, where the figure does not hold a number that is absent from the printed audit.
- `partE_validation` scripts other than `check_suite.py` and `check_nltha_engine.py`, beyond their names.
- The 577-row journal file. It is not on disk. Its count is in `LOG.md`, the handoff, and the retry log.
- `results/archive/` in a fresh clone. It is gitignored. `.gitignore` also ignores `results/*/`.
- Which OpenSeesPy build wrote the November journal. Today's install is 3.8.0.0. The environment file does not pin it.

No file in this map was modified.

## Teaching readiness and remaining evidence gaps

Commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`. The label table is in `B-diaphragm-rom-seismic.md`.

A lesson that quotes a file from the first table above is quoting the research implementation. A lesson that builds a two-spring model, a four-fibre section, or a sine pulse is an Academy exercise. The exercise may use the same equation. It does not update the journal.

The source map is ready to tell a student which file holds which claim. It is not a reproduction script. `check_nltha_engine.py` was read and not run. A passing sentence about that file would be an invention.
