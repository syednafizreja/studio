# Source and evidence register

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

This register records what the curriculum expansion actually opened, and what the quality-assurance pass on 2026-12-02 opened after that. A study-record number was not recomputed by rerunning a solver. No CalculiX, OpenSees, or test suite was executed. Local checkouts were read in place. They were not pulled and not committed.

The five reconciliation statuses are defined in `docs/ACADEMY_VISION.md`.

Marks are defined in `docs/ACADEMY_VISION.md`.

## Live application

| Item | Commit | What was used |
| --- | --- | --- |
| `syednafizreja/studio` at `C:\Users\ASUS\studio` | `9a8a19e`, "Teach the idea before the room asks for it." | The existing Academy documents, the five-chapter boundary, and the audit already recorded there. The application files were not edited. `origin/main` matched that commit at the time of the earlier audit. This pass did not re-open `src/balance.js`. |

The live numerical marks for the count, the teaching constants, and the test rules remain those in `docs/CONTENT_STANDARDS.md` and `docs/ACADEMY_ARCHITECTURE.md`.

## Repositories opened for this plan

| Project | Path read | Commit read | Files this pass used |
| --- | --- | --- | --- |
| B, diaphragm | `C:\Users\ASUS\diaphragm-rom-seismic` | `32c8121` | Source-level pass: `wall_frame_nltha.py` (fibres, hinges, HHT, EDPs), `error_law.py`, `run_nltha_matrix.py`, `reduced.py` through the Timoshenko element, `plate_fe.py` membrane and S8R deck, `ground_motions.py` spectrum and scale rules, `mander`, coupling factors and `_cross`, journal recount. Waveform samples not opened. See the companion deep dives |
| C, ShellBench | `C:\Users\ASUS\ShellBench` | `e3a724f` | `README.md`, `src/shellbench/` names, `calculix.py` header, `anchor_frame.py` header, `rsa.py` and `figures.py` matches for spectrum language, `data/carbon_factors.csv` header rows |
| D, ShellForm | `C:\Users\ASUS\ShellForm` | `063352b` | `README.md`, `src/shellform/formfind.py` header, package names. A search for `dxf` and `ifc` in Python and Markdown found no matches |
| E, ribs | `C:\Users\ASUS\ComputationalEngineering\P2_ribs_vs_thickness` | `d2f850e` | `README.md`, `report/report.md` opening and the V60 table, `src/ribshell/zonal.py` header, `mesh.py` Gmsh calls, `study/s03_optimise_E.py` CMA-ES import, `study/s07_exports.py` IFC and DXF header |
| F and G, diagrid | `C:\Users\ASUS\diagrid-seismic-opt\diagrid-seismic-opt` | `1f64840` | `README.md`, `constitutive_sma.py`, `thermodynamics.py`, `dataset.py` sampler, `surrogate_gp.py` kernel, `optimize_nsga2.py` and `solver_opensees.py` matches, `diff_ident_sciml.py` torch import |
| H, pavement | `C:\Users\ASUS\nano-wma-pavement-carbon` | `86d2952` | `README.md`, `docs/MODEL.md` |
| ShellLab | `C:\Users\ASUS\ShellLab` | `1375fb3` | `README.md` through the force-density statement |
| I, plate metrology | `C:\Users\ASUS\chassis-plate-cnc` | `a61f184` | `README.md` through the limits table |
| A, thesis | Public GitHub `syednafizreja/lateral-load-capacity-design-rc-frame` | Default branch README via `gh api` on 2026-12-02. No local checkout at the paths tried | README only. The thesis PDF and the drawing PDFs were not opened in this pass |

Each local `main` matched `origin/main` when the commit was read. The diaphragm checkout has untracked logs `results/nltha_matrix_retry.log` and `results/nltha_matrix_run.log`. They were read on 2026-12-02. The run log ends at 500 of 605 and error-law `R^2` 0.4280 on 37 points. The retry log ends at 577 of 605 and `R^2` 0.6844 on 44 points. The journal, 588 of 605, and `error_law_fit.json`, `R^2` 0.71535230005656 on 44 points, supersede those tails. The logs are not part of the curriculum and must not be committed.

## Public README facts used as study-records

These are the claims the dossiers are allowed to teach as the repositories' own statements. They are not new calculations.

**Project A.** Four-storey cast-in-place frame, about 3,500 m², storey height 3.6 m, hand calculation to GB 50009-2012, GB 50010-2010, and GB 50011-2010, intensity 7 (0.10g), wind 0.30 kN/m², two-cycle moment distribution, D-value method, drift limit 1/550, ground-storey seismic drift 1/1126 from 4.04 mm over 4550 mm. Spans 7.2 m, 6.6 m, 7.2 m. Columns 600 by 600 mm. Slabs 120 mm, two-way, yield-line. C40, HRB400, HPB300. Twelve architectural and six structural drawings. The README lists arithmetic notes a reader must not smooth over, including the beam BC stiffness inconsistency. Licence CC BY 4.0. The drawings are not construction documents.

**Project B.** CalculiX S8R diaphragm audit and an OpenSeesPy nonlinear time-history benchmark. Eleven ESM 3.0 Eurocode 8 site-class B records. The current stored matrix has 605 analyses and 588 converged. See the reconciliation below before quoting 577. Printed stiffness errors include 9 of 11 rung-4 rows outside 5%, X-strut panel errors +9.83% and +12.74%, and a w-lock deflection of −51.75% against the Timoshenko beam, which is not the building stiffness multiplier. Anchor alpha values 66.558, 57.722, 28.861. `alpha_crit` 0.04429227676355003. DOI named in the README: 10.5281/zenodo.24598960. `partD_optimise` is not in the repository. The Timoshenko formula in `reduced.py` includes `k = 5/6` and an author-to-confirm note.

**Project C.** 36 buildings, 5,184 shell-floor designs, 287 tests. Median whole-building A1-A3 saving 5.7% (5.66% in the verdict file) in 32 of 33 buildings, floor median 14.3%. H1 partly supported, H2 not supported, H3 not supported, H4 partly supported. Screening-level elastic analysis. Codes named: GB 50009, GB 50010, GB 50011, GB/T 51366. Concept DOI 10.5281/zenodo.23851675. Dataset DOI 10.5281/zenodo.24194144. Seismic path inspected at the level of `rsa.py`: base-shear and response spectrum, not a nonlinear time-history campaign.

**Project D.** 168 sized designs, 84 paired cells, 79 within 5%. Force density, Schek 1974, seismic-aware load as Michiels and Adriaenssens. CalculiX sizing. Concept DOI 10.5281/zenodo.24084110, which is the all-versions pointer in the README. `CITATION.cff` at `063352b` also records v0.2.0 as 10.5281/zenodo.24281917 and v0.1.0 as 10.5281/zenodo.24084111. The site CV cites 24281917. Those are version identifiers of one archive, not two result sets. Verification table V1 to V5 in the README, including a force-density residual below 2.5e-11 N. 125 tests stated in the quick start. ShellLab is named as the browser solver checked against ShellForm output. `fe.py` was not opened.

**Project E.** Hypothesis not supported. Linear factors at V60 against the uniform shell: B +16.05%, E +25.74%, D −31.10%, with the absolute factors in `report/report.md`. CMA-ES on the thickness field. Gmsh meshes. CalculiX S8R and B32R. IFC4 and DXF in `study/s07_exports.py`. Scordelis-Lo and Zoelly checks recorded in the report. Carbon factor marked author to confirm. The report says CalculiX 2.23 rejects `*STATIC, RIKS`.

**Projects F and G.** 80 paired canopies. Mean absolute residual drift 0.0659% steel to 0.0175% NiTi, lower on 66 of 80. Mean peak roof drift 1.788% to 3.397%, higher on 80. Mean A1-A3 difference +620.9 kgCO2e. Tangent relative error 1.85e-10. Identification point error 7.28% on `eps_L` at 3% stress noise. NSGA-II, Matérn ν = 2.5, Latin hypercube of five variables. The 1D law is isothermal. The frame uses SelfCentering or the steel alternative and does not integrate the return map. Motions are synthetic, seeds 101, 202, and 303. Published table is seed 101 at 0.40 g. Helmholtz free energy and discrete dissipation were read from `thermodynamics.py`. Default parameters were read from `NiTiParams`.

**Project H.** Fatigue life 15.0 to 19.3 years. Year-15 rut 10.0 to 5.6 mm. Annualised A1-A3 4.41 t to 3.25 t per lane-kilometre per year, −26.5%. Monte Carlo 14 to 43%, n = 1500, seed 2026, Spearman 0.83 on `beta_f`. Axisymmetric 9-node elements. Manuscript described as under review at Discover Civil Engineering. Package name `pavecarbon`.

**ShellLab.** Browser force-density solver, banded Cholesky when every `q` is negative, JSON and OBJ export. Lateral load is not a seismic check. Commit `1375fb3`.

**Project I, plate.** 160 by 130 mm plate, G-code, a height-map check, and the README limit that the check is a height map rather than a cut on a machine. This is the inspected metrology example. It is not the cyclic NiTi laboratory.

## CV-described, not inspected as source in this pass

- The two-year Denco Manufacturing record of cyclic NiTi durability, micro-CNC work, and failure analysis, as stated on the portfolio. No Denco data file was opened.
- Any manuscript sentence that goes beyond the README and the source files listed above.
- AutoCAD as the original drawing tool of the 2023 thesis. The public repository holds PDFs.
- Rhino, Grasshopper, Karamba3D, FreeCAD, ParaView, and PyVista. They were not found as dependencies of the packages searched in this pass. They remain optional or absent in `docs/TOOL_MASTERY_MAP.md`.

## Corrections the curriculum must keep

- ShellBench's seismic assessment, as inspected, is elastic and spectral. Nonlinear time history belongs to Projects B and F, on different models.
- Project F's structural NiTi fuse is a flag-shaped SelfCentering member. The thermodynamically checked return map is a different module in the same repository.
- IFC4 and DXF are implemented in the ribs study, not in the ShellForm sources searched here.
- EN 15978 is not the source of a ShellBench numerical factor. `data/carbon_factors.csv` cites GB/T 51366-2019 Table D.0.1 and the other rows named in that file. `paper/audit/REVIEWER_RISK_AUDIT.md` mentions EN 15978 as a question a reviewer might ask about omitted modules. That sentence is not a factor.
- The diaphragm count to teach is 588 of 605, from the current journal. 577 of 605 is the earlier journal, preserved in `LOG.md`, an older `docs/handoff.md` paragraph, and site commit `751256d`. It is not the current CV.
- Project F's canopy analysis uses OpenSees `SelfCentering`. `niti_update` is called from `optimize_nsga2.py` only inside `_constitutive_metadata`, and from the material modules. It is not the frame integrator.
- Project A's public README is a calculation book and drawings. It is not an OpenSees model.
- The diaphragm repository's own text still contains a locked bay record whose older sentences say the building loop is absent, while the current layout section says Part C holds the wall-frame matrix. Teaching uses the current layout section and the facts lock, and it does not pretend those two layers are the same paragraph.

## Reconciliation on 2026-12-02

Statuses use the five words in `docs/ACADEMY_VISION.md`. "Read" means the file was opened. It does not mean the solver was run.

### Diaphragm convergence

| Status | Fact | Where |
| --- | --- | --- |
| VERIFIED IN SOURCE | 605 rows, 588 with `converged` true, 17 false. The 17 are 8 `NormDispIncr 1e-5`, 7 `NormDispIncr 1e-6`, and 2 `timeout 180s`. By model: rigid 121/121, `rom_wlock` 121/121, `rom_xstrut` 117/121, `s8r_uncracked` 115/121, `s8r_cracked` 114/121. Each model has 121 rows because 7 archetypes run at 0.25 g and 4 of them also run at 0.35 g, on 11 records. | `C:\Users\ASUS\diaphragm-rom-seismic` at `32c8121`. `results/nltha_matrix_journal.csv`, `results/nltha_matrix_full.csv`, `results/nltha_summary_by_archetype.csv` (sums 605 and 588), `results/nltha_coverage.json` keys `n_runs` 605 and `n_converged` 588. Commit was not changed by this pass. |
| VERIFIED IN SOURCE | The manuscript states the same 588 and the same split of the 17 failures: eight at the 1e-5 test, seven remaining on 1e-6, two at the 180 s cap. Six uncracked, seven cracked, four X-strut. No rigid run and no w-lock run among the 17. | `paper/main.tex` convergence paragraphs. `paper/audit/FACTS.md` line "Runs: 605. Converged: 588." |
| VERIFIED IN SOURCE | Current CV text is 588 converged, 97.19%. 588/605 is 97.19% to two decimals. | `syednafizreja.github.io` `src/pages/cv.astro`, and the text extracted from `public/cv/CV_Syed_Nafiz_Reja_Hasib.pdf`. The HTML was updated in commit `849b4fa`, which replaced the 577 sentence introduced in `751256d`. |
| VERIFIED IN SOURCE | An earlier journal had 577 of 605 converged. The first 605-run pass stored 500 converged rows. A retry of failed keys left 577. The 28 failures then were 18 at 1e-5, 5 at 1e-6, and 5 at the 180 s cap. A later pass kept 363 rigid, uncracked, and cracked rows and reran 242 X-strut and w-lock rows after the building multipliers became 0.88699471 and 2.39952438. That journal is the 588 count. 577/605 is 95.37% to two decimals. | `LOG.md` and `docs/handoff.md` in the same checkout. The newer handoff paragraph is the 588 rerun. The older paragraph is the 577 journal. Both paragraphs are still in the file. |
| VERIFIED IN SOURCE | `docs/decisions.md` also records a resume snapshot of 444 of 605, when 603 keys were already stored and two missing rows were timeouts. That is an earlier incomplete journal, not a third current total. | `docs/decisions.md`, NLTHA journal resume row. |
| STATED IN CV OR MANUSCRIPT | The four Research CV PDFs under `C:\Users\ASUS\Research\CV` do not contain 577, 588, or 605. The CV that stated 577 is the site CV at commit `751256d`, not those PDFs. | PDF byte search and text extraction, 2026-12-02. |

The two figures are the same 605-key matrix at two stages. They are not two studies, and they are not two ways of labelling one unchanged set of failures. The Academy sentence of 588 matches the current result files, the current manuscript, and the current site CV. The 577 sentence is outdated. Teaching quotes 588 and says what 577 was.

A later source pass on the same commit, still without running a solver, read the fibre assignment, the HHT loop, and `error_law.py`. The wall web is tagged `cover` on both branches of the confinement test. `error_law.fit()` scores four closed forms with no free coefficient. The ductility score uses steel strains from the same uncracked runs. That `R^2` is an in-sample fit, not predictive validation. The observation is the centre-line interstorey drift-ratio percent error (`peak_column_isd` stored as `peak_midspan_drift`). The predictor is a two-mass CQC spectral-displacement percent error. The 17 failed rows were listed from the journal on 2026-12-02. Companion notes: `docs/project-deep-dives/B-diaphragm-source-map.md`, `B-diaphragm-mathematical-foundations.md`, `B-diaphragm-laboratory-sequence.md`, `B-diaphragm-viva-bank.md`, `B-diaphragm-verification-matrix.md`.

A readiness pass on the same commit, still without a solver, compared the journal with `_plan` (`use_full = False`, four bounding archetypes at 0.35 g) and found 605 unique keys. It read the two untracked logs, the 44 error-law points, the ground-motion hashes and local sidecars, and OpenSees v3.8.0 `MinMaxMaterial.cpp` and `HHT.cpp`. `MinMax` in that tag does not fail the Newton step. HHT argument 0.9 is `gamma = 0.6` and `beta = 0.3025` in that tag. Spectra were not recomputed. `fit()` was not called. The teaching labels are in `docs/project-deep-dives/B-diaphragm-rom-seismic.md` under "Teaching readiness and remaining evidence gaps".

Project B at `32c8121eb29e03bcdcc2e54d5dc1acbf76381911` is ready to freeze as a source-level educational dossier with the caveats in that section. It is not a reproduction package for the 605 runs. The research repository was not modified by this register entry. Academy exercises and the research implementation stay distinct: a toy section, a sine pulse, and a one-member cantilever do not update the journal.

### Coupling and the w-lock percentage

| Status | Fact | Where |
| --- | --- | --- |
| VERIFIED IN SOURCE | `alpha_crit` 0.04429227676355003, `alpha_floor` 0.0007450520540906048, anchors 66.558, 57.722, and 28.861, half-spring shifts 0.01329228%, 0.015275881%, and 0.02977328% in that anchor order, and the largest half-spring shift 12.878585% at alpha 0.01. Current factors in the same file: X-strut 0.88699471, w-lock 2.39952438. | `results/coupling_threshold.json` |
| STATED IN MANUSCRIPT | The printed −51.75% compares the w-locked shell, 0.00841 mm, with the Timoshenko beam, 0.01743 mm. Against free S8R at 0.02018 mm the stiffness ratio is 2.39952438. The plateau argument is a different 50%: halving `K_d` at alpha about 29 to 67. | `docs/decisions.md` and `paper/main.tex`. The audit CSV that stores the millimetre prints was not re-opened in this pass. |
| VERIFIED IN SOURCE | `kd_timoshenko` uses `k = 5/6`, cancels `q` by evaluating the deflection at `q = 1`, and the module says the author is to confirm `k` for a shell diaphragm. | `partA_mechanics/reduced.py`, functions `timoshenko_midspan` and `kd_timoshenko` |

### ShellBench carbon

| Status | Fact | Where |
| --- | --- | --- |
| VERIFIED IN SOURCE | A1-A3 in this code is the sum of quantity times the factor in `data/carbon_factors.csv`, per element, then per square metre of floor. The module docstring calls that product-stage carbon. It does not split A1, A2, and A3, and it does not read EN 15978. | `src/shellbench/carbon.py` module docstring and `carbon_rows`. `docs/anchor_notes.md` rule 10. |
| VERIFIED IN SOURCE | Concrete and rebar rows name GB/T 51366-2019 Table D.0.1. C40 at 340 kgCO2e/m³ is the mean of C30 (295) and C50 (385), labelled a judgement. Other rows name Oval et al. (2023) and a foamed-fill calculation. | `data/carbon_factors.csv` at `e3a724f` |
| VERIFIED IN SOURCE | Base H1: 33 buildings, 32 with positive `S_b`, median `S_b` 0.0566346, minimum −0.00331251, maximum 0.306756, median `S_f` 0.143377. Dropping grade I: 26 buildings, median `S_b` 0.0565499, maximum 0.0963668. | `results/verdicts_summary.csv` rows `base,H1` and `drop_grade_I,H1` |
| STATED IN CV OR MANUSCRIPT | 287 tests, and the elastic response-spectrum path. This pass did not execute pytest and did not line-read `rsa.py` again. | README, as previously registered |

### ShellForm, ShellLab, and the ribs study

| Status | Fact | Where |
| --- | --- | --- |
| VERIFIED IN SOURCE | No `ifc` or `dxf` match in ShellForm Python. IFC4 and DXF are written by `study/s07_exports.py` in the ribs repository, using `ifcopenshell` with `version="IFC4"`. | ShellForm at `063352b`. Ribs at `d2f850e`. |
| VERIFIED IN SOURCE | The ribs package implements force-density form-finding in `src/ribshell/form.py`. It describes that shape as force density plus a bicubic interpolant. It does not import ShellForm. | `form.py` module docstring |
| VERIFIED IN SOURCE | CMA-ES is `cma.CMAEvolutionStrategy` in `study/s03_optimise_E.py`. Linear buckling uses CalculiX `S8R` and `B32R` in `study/s02_variants.py` and `verify/ccx_capabilities.py`. Geometrically nonlinear runs use `*STATIC` with `NLGEOM` in `src/ribshell/gnia.py`. The capability note says this CalculiX build ignores `*STATIC, RIKS`. | Those files at `d2f850e` |
| NOT YET INSPECTED | ShellForm element formulation, the preregistration file, and `paper/numbers.md`. The 79-of-84 sentence remains a README study-record. | `fe.py` and those docs were not opened |
| EDUCATIONAL PROPOSAL | A two-bar force-density residual in the Academy, before either repository is opened. | Dossier D, Layer 4 |

### Diagrid and the NiTi law

| Status | Fact | Where |
| --- | --- | --- |
| VERIFIED IN SOURCE | The canopy fuse is OpenSees `SelfCentering` for NiTi and `Steel02` for steel. `run_seismic_analysis` lives in `solver_opensees.py`. `dataset.py` imports that module. | `src/diagrid_opt/solver_opensees.py` around the material block. Commit `1f64840`. |
| VERIFIED IN SOURCE | `constitutive_sma.py` defines `niti_update`. `optimize_nsga2.py` calls it inside `_constitutive_metadata` to record a tangent error and a dissipation. That call is not the structural integrator. `solver.py` is a Newton solve for a target stress and imports the legacy `niti.py` update. `diff_ident_sciml.py` calls `niti_update` for identification. | Those modules |
| VERIFIED IN SOURCE | Stored tangent relative error `1.8504164817172542e-10`. The README rounds it to 1.85e-10. | `paper/FACTS.md` and the value it attributes to `data/pareto_canopies.json`. This pass read the FACTS paragraph. It did not recompute the difference. |
| NOT YET INSPECTED | A fresh count of the 80 paired canopies from the design table. Residual drift, peak drift, and +620.9 kgCO2e remain README and CV study-records. | Design CSV not re-counted in this pass |

### Pavement

| Status | Fact | Where |
| --- | --- | --- |
| VERIFIED IN SOURCE | Hot-mix fatigue life 15.0 years and rut at 15 years 10.0 mm. Nanosilica warm mix fatigue life 19.349 years, governing life 19.349 years, rut at 15 years 5.607 mm. Annualised carbon 4.414 t and 3.246 t, change 26.47%, production share 0.172, asphalt mass 1,080 t. Modulus at the stored reference 6,189.46 MPa. Monte Carlo `n` 1500, seed 2026, Spearman on `beta_f` 0.827, annualised-change percentiles 13.88% to 42.91%. Warm mix without the nano benefit: governing life 9.709 years. `dG_poor_pct` −46.53. | `C:\Users\ASUS\nano-wma-pavement-carbon` at `86d2952`, `results/results.json` |
| NOT YET INSPECTED | The finite-element assembly source was not line-read in this pass. Transfer functions remain as `docs/MODEL.md` states them. No field performance file was found or claimed. | `docs/MODEL.md` was the previous pass. The mesh object in `results.json` says 1,280 elements. |

### Experiment and the thesis

| Status | Fact | Where |
| --- | --- | --- |
| STATED IN CV OR MANUSCRIPT | Cyclic NiTi durability, micro-CNC, and failure analysis at Denco Manufacturing, 2024–2026, as the portfolio bio states it. | Site CV and About material. No laboratory record was opened. |
| NOT YET INSPECTED | The thesis calculation book and the drawing PDFs. Project A's numbers remain the public README. | No local checkout was used in this pass. |
| VERIFIED IN SOURCE | The plate repository remains a height-map check of G-code, not a cyclic material test. | Previously registered at `a61f184`. This pass did not reopen the Python. |

## Not done

- No test suite in a research repository was executed.
- No CalculiX, OpenSees, or Monte Carlo job was run.
- The thesis PDF was not read page by page in this pass. Drift arithmetic used here is the arithmetic the public README already prints.
- `paper/FACTS.md` in the diagrid repository was not re-read line by line. The README points at it for counts and gaps. A later studio that quotes a figure beyond the README must open that file first.
- ShellForm's `paper/numbers.md` was not opened. The dossier uses the README's figures and says so.
- The Project B readiness pass did not rerun CalculiX, OpenSees, `fit()`, or the 605 analyses. OpenSees v3.8.0 source files were read. That is not a solver run.

## Teaching readiness and remaining evidence gaps

Project B, commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`, can be frozen as a source-level educational dossier. The label table is in `docs/project-deep-dives/B-diaphragm-rom-seismic.md`. Every companion Project B note has a section of this name and points at that table.

The dossier is not a claim that the 605 analyses, the spectra, or `check_nltha_engine.py` were re-executed. Academy exercises are labelled pedagogical unless they reproduce a stored arithmetic identity. A toy section, a sine pulse, and a one-member cantilever do not update the journal.

Remaining gaps that would change a taught number: mesh files, original ASC text, a recomputed spectrum, the OpenSees build that wrote the November journal, a yielded damping check, a held-out CQC score in a new file, and the author-to-confirm code clauses.
