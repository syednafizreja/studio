# Project B viva bank

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

Cards B-1 and B-2 in `B-diaphragm-rom-seismic.md` stay the short plateau card and the short matrix card. The cards here go further. They do not replace those two.

Each card has seven parts: what is tested, prerequisites, a complete answer, the equation or the file, a weak answer, a follow-up, and a defence move. Difficulty is Beginner, Undergraduate, Advanced, or Research. Answers use `C:\Users\ASUS\diaphragm-rom-seismic` at `32c8121`.

## Beginner

### B-B1. Why the floor is in the model

1. **Tested.** Whether the learner can say what a diaphragm does, without a stiffness matrix.
2. **Prerequisites.** A free-body sketch of one storey. No dynamics course.
3. **Answer.** The walls and frames are the vertical pieces that resist sideways load. The floor is what makes them move together. If the floor is flexible, the middle of the plan can move differently from the walls at the ends, so the frames between the walls take a different share.
4. **Evidence.** Layer 1 of the dossier. The code consequence is `elasticTimoshenkoBeam` along the fishbone, or `equalDOF` when the variant is rigid.
5. **Weak answer.** "The diaphragm is the slab thickness in bending under gravity." Gravity bending of the slab is a different problem. This study is in-plane stiffness.
6. **Follow-up.** Point to the middle of a long floor and to a wall at the end. Which one moves more if the floor is soft?
7. **Defence.** Draw two masses and one spring between them. The spring is the floor. If the spring is removed, the masses do not share the load.

### B-B2. Rigid and flexible

1. **Tested.** The kinematic meaning, not a code clause.
2. **Prerequisites.** B-B1.
3. **Answer.** Rigid means the nodes at one floor are tied so their in-plane motion is one shape. In this source that tie is `equalDOF` on the master. Flexible means those nodes can differ, and a beam stiffness resists the difference.
4. **Evidence.** `FACTORS["rigid"]` is infinity. `build` uses that branch. A finite factor multiplies `kd_timoshenko`.
5. **Weak answer.** "Flexible means the building will collapse." Flexibility is a modelling assumption about the floor, not a verdict on safety.
6. **Follow-up.** Can a flexible-floor model still have stiff walls?
7. **Defence.** Yes. `dual_L4_3s` has walls and a small alpha. The walls are stiff. The floor, relative to those walls, is not.

### B-B3. A failed run still counts

1. **Tested.** Whether 588 is understood as 588 finished and 17 unfinished, out of 605.
2. **Prerequisites.** The idea of a loop over cases.
3. **Answer.** The plan has 605 analyses. 588 reached the end of the record inside the convergence rules. 17 did not. The 17 stay in the denominator. Quoting 588 alone hides the plan.
4. **Evidence.** `results/nltha_matrix_journal.csv`, recounted 2026-12-02. Coverage JSON keys `n_runs` and `n_converged`.
5. **Weak answer.** "The tests passed, so all 605 are fine." `check_suite.py` does not run the time histories.
6. **Follow-up.** What is 577?
7. **Defence.** The previous journal of the same 605 keys, before the X-strut and w-lock rows were rerun. It is in the log. It is not the current CSV.

## Undergraduate

### B-U1. Timoshenko and Euler-Bernoulli

1. **Tested.** Shear deformation, and where the source keeps it.
2. **Prerequisites.** `M = EI phi` and a shear strain.
3. **Answer.** Euler-Bernoulli says plane sections stay normal to the axis, so shear deformation is zero. Timoshenko adds a shear angle. In `beam_on_springs` the parameter `phi = 12 EI / (k G A L_e^2)` multiplies into the beam matrix. `phi = 0` is the Euler-Bernoulli matrix. The diaphragm beam does not take that limit. `k = 5/6` is the value in the file, marked for the author to confirm for a shell.
4. **Evidence.** `reduced.py`, `beam_on_springs`. Closed form `timoshenko_midspan` adds `q L^2 / (8 k G_t D)` to the bending deflection.
5. **Weak answer.** "Timoshenko is for short beams only, so a floor does not need it." A floor diaphragm is deep relative to its span in the in-plane model. The shear term is the reason the file keeps `k`.
6. **Follow-up.** Show that `K_d` does not depend on `q`.
7. **Defence.** Both terms of `d` scale with `q`, so `q` cancels in `q L / d`. The code forces the point by calling the deflection at `q = 1`.

### B-U2. Two stiffnesses, one alpha

1. **Tested.** `alpha = K_d / K_f` and the plateau.
2. **Prerequisites.** Springs in series or in parallel.
3. **Answer.** Alpha is diaphragm stiffness over frame stiffness. At the three anchor frames, alpha is about 67, 58, and 29. Halving `K_d` changes shear share or peak interstorey drift by a few hundredths of a percent. Below `alpha_crit` of about 0.044, the same 50% error can exceed 5%. The largest half-spring shift stored is about 12.9% at alpha 0.01.
4. **Evidence.** `results/coupling_threshold.json`. Log interpolation is `_cross` in `coupling_regime.py`.
5. **Weak answer.** "A 50% stiffness error always causes a 50% drift error." The drift error depends on alpha.
6. **Follow-up.** Name a wall-frame archetype whose modal alpha is near the sensitive edge.
7. **Defence.** `dual_L4_3s` has alpha 0.04316 in `archetype_modal.csv`. That is a different model from the three-frame anchors. Say so.

### B-U3. What a fibre section returns

1. **Tested.** Stress resultants, not a solid element.
2. **Prerequisites.** `sigma = E epsilon` and a first moment.
3. **Answer.** The section is cut into small areas. Each area has a uniaxial strain `epsilon_a - phi y` and a uniaxial stress. Axial force is `sum sigma A`. Moment is `sum sigma A y`. The joint concrete is not meshed.
4. **Evidence.** `section_equilibrium` in `wall_frame_nltha.py`.
5. **Weak answer.** "Fibres model bond and the joint in 3D." They do not. Bond slip is absent.
6. **Follow-up.** Why does `N = 0` still need a search?
7. **Defence.** Concrete is not symmetric in tension and compression. The neutral axis moves until the stresses balance. Curvature and axial strain are two unknowns.

### B-U4. Spectrum and history

1. **Tested.** What each tool returns.
2. **Prerequisites.** A single oscillator.
3. **Answer.** A response spectrum is the peak response of many oscillators to one ground motion, or a code shape that stands in for that peak. A time history is the path. This study selects and scales records with a spectrum, then integrates the wall-frame in time. The error law goes back to a spectrum for a two-mass estimate.
4. **Evidence.** `ec8_se`, `response_spectrum`, `run_nltha`, `two_dof_error`.
5. **Weak answer.** "The matrix is a response-spectrum analysis." The 605 runs are HHT time histories.
6. **Follow-up.** What does the scale factor multiply?
7. **Defence.** The ground acceleration in g. The 0.35 g factor of each record is 1.40 times its 0.25 g factor. The plateau at 5% and 0.25 g is 0.75 g from `a_g S * 2.5`.

## Advanced

### B-A1. Continuum, beam, and truss

1. **Tested.** Whether three diaphragm models stay distinct.
2. **Prerequisites.** B-U1 and the audit prints.
3. **Answer.** The continuum is a linear CalculiX `S8R` shell. Membrane rigidities come from affine boundary strains and the work of the reactions. The beam uses those rigidities in the Timoshenko formula. The X-strut grid matches `E_t` and `G_t` on one panel, then is softer than the shell as a deep beam: factor 0.88699471. The w-lock shell holds vertical displacement and is stiffer: building factor 2.39952438. The time-history model multiplies `K_d`. It does not remesh the vault.
4. **Evidence.** `plate_fe.py`, `calibrate_panel`, `FACTORS`, the deflections 0.02018 mm, 0.01743 mm, 0.00841 mm, and 0.11915 mm against 0.13433 mm.
5. **Weak answer.** "The −51.75% is the nonlinear drift error." That print is w-lock deflection against the Timoshenko beam, 0.00841 mm against 0.01743 mm.
6. **Follow-up.** Why is 1.1274 the wrong X-strut factor?
7. **Defence.** 1.1274 is the extra-deflection ratio turned upside down. The truss deflects more, so `K_test/K_S8R` is below 1. The old decisions row that says 1.1274 is history.

### B-A2. Material model that was actually assigned

1. **Tested.** Cover, core, web, and the anchor-frame difference.
2. **Prerequisites.** A uniaxial concrete curve.
3. **Answer.** The wall-frame uses zero-tension `Concrete01`. Cover peak is −30 MPa at strain −0.002, residual −6 MPa at −0.005. Column cores and wall boundaries use Mander, then the same 0.20 residual. Steel is `Steel02` at 500 MPa with `b = 0.01`. The wall web is tagged `cover` on both branches of the test that looks like confinement. The anchor frame in `rc_frame_nonlinear.py` is a different law, `Concrete02`, on a different geometry. A parallel elastic sliver of `1e-4 E_c` keeps the tangent. The source comment says `MinMax` fails a trial outside ±0.05. OpenSees v3.8.0 returns success from that trial, zeroes the stress, and keeps a tangent of `1e-8` times the initial modulus. After that failed state is committed, the section stays failed.
4. **Evidence.** `_concrete_law`, `wall_fibers` lines that set `law = "cover"` twice, `mander`.
5. **Weak answer.** "The web is confined because the `if` checks the cover." The assignment after the test is still `cover`.
6. **Follow-up.** What does a converged run still fail to represent?
7. **Defence.** Tension stiffening, a confined web, bond, an upper-wall hinge, and a fibre beam. Beams are `0.5 EI` rotational springs. Upper wall storeys are elastic.

### B-A3. Damping and the integrator

1. **Tested.** What is chosen in the source, as distinct from a textbook menu.
2. **Prerequisites.** Modal damping and a one-step integrator.
3. **Answer.** Rayleigh coefficients match 5% at T1 and T3. The call is `ops.rayleigh(a_m, 0, 0, b_k)`. In OpenSees v3.8.0 that order is mass, current stiffness, initial stiffness, committed stiffness, so only the mass term and the committed-stiffness term are nonzero. Periods are elastic periods after gravity. If the eigen returns fewer than three modes, `T3` becomes 0.3 times the last period. The integrator call is HHT with argument 0.9. On the v3.8.0 one-argument constructor that is `gamma = 0.6` and `beta = 0.3025`, with equilibrium at `t + 0.9 dt`. Argument 1 is Newmark. The script controls the test, the line search, the step cut, and the 180 s process kill. The line-search tolerance 0.8 is not the convergence tolerance.
4. **Evidence.** `rayleigh_committed`, `ops.integrator("HHT", 0.9)`, `_one_step`, `TIMEOUT_S = 180`.
5. **Weak answer.** "Damping is 5% throughout the yielding response." The 5% is the elastic-period target. After yield the committed-stiffness coefficient is not retuned.
6. **Follow-up.** Why `UmfPack`?
7. **Defence.** P-delta makes the tangent unsymmetric. The comment says a banded symmetric solver was the step cost.

### B-A4. The drift that enters the error law

1. **Tested.** Name discipline.
2. **Prerequisites.** The EDP list in `_history_edps`.
3. **Answer.** `peak_column_isd` is the maximum absolute storey displacement difference on the centre line, divided by 3.3 m. The matrix stores it as `peak_midspan_drift`. The error law scores `midspan_drift` percent error against the uncracked reference. `peak_diaphragm_drift_m` is a different quantity, in metres, the offset from the wall chord. The CQC predictor is a percent error in two-degree spectral displacement, not that metre offset.
4. **Evidence.** `_history_edps`, `run_nltha_matrix.py` assignment `peak_midspan_drift = peak_column_isd`, `fit()` filter `edp == "midspan_drift"`.
5. **Weak answer.** "Mid-span drift in the fit is the in-plane diaphragm drift in metres." The percent error would not be comparable to a CQC percent if one side were metres and the other a ratio. Both sides of the score are percents. The observation percent comes from the centre-line drift ratio.
6. **Follow-up.** What happens to a pair if the uncracked run failed?
7. **Defence.** The pair is dropped. The median is over the records where both converged. That changes the sample. It does not fill in the missing run.

### B-A5. CQC, without calling it a regression

1. **Tested.** The correlation formula and the status of `R^2`.
2. **Prerequisites.** Two modes and a residual sum of squares.
3. **Answer.** `rho_ij` is the Der Kiureghian coefficient at 5% damping. It is 1 when the two frequencies match. Modal mid-span peaks are combined with that coefficient. Four closed forms are scored on the same 44 medians. There is no fitted slope. The ductility form uses `mu` from the same uncracked steel strains divided by 0.0025, so it is not a prediction on new data. `R^2` of 0.71535230005656 and RMSE of 11.423719738844271 percentage points are the in-sample score. The appendage `R^2` is negative because that predictor is worse than predicting the mean.
4. **Evidence.** `_rho_cqc`, `two_dof_error`, `_ductility_table`, `_r2`, `error_law_fit.json`.
5. **Weak answer.** "The regression was validated at `R^2 = 0.72`." There is no regression, and there is no held-out set.
6. **Follow-up.** Why can the code-spectrum score differ from the suite-mean score if a uniform scale cancels in a percent?
7. **Defence.** The two spectra have different shapes. `ec8_se` is not the mean of the eleven records. A uniform multiplier would cancel. A different shape does not.

## Research

### B-R1. What can be defended as the contribution

1. **Tested.** The claim that survives the file limits.
2. **Prerequisites.** The verification matrix.
3. **Answer.** The work maps linear continuum diaphragm stiffness onto a small set of factors, runs those factors through a yielding wall-frame on eleven scaled records, and shows that a closed-form two-mass CQC error tracks the median drift-ratio error better than an appendage oscillator, inside the sample. It also shows a region of alpha, on a different three-frame model, where a large stiffness error barely moves drift. The defensible sentence stops before experimental validation, before a fitted predictor, and before a claim that every one of the 605 runs converged.
4. **Evidence.** Journal 588 of 605. Factors 0.88699471 and 2.39952438. Scores in `error_law_fit.json`. Coupling JSON. No laboratory test in the tree.
5. **Weak answer.** "The study proves rigid diaphragms are acceptable for wall-frames." Several wall-frame alphas sit near or below the sensitive edge. The anchor frames sit on the plateau. Those are different sentences.
6. **Follow-up.** What would a reviewer ask you to rerun if you changed the web from cover concrete to a confined law?
7. **Defence.** The section check, then the affected time histories. Re-reading the old CSV would certify a stale file. The web change is new research until those runs exist.

### B-R2. Model-form error and the 17 rows

1. **Tested.** Separation of numerical failure from modelling bias.
2. **Prerequisites.** B-A2 and B-B3.
3. **Answer.** The 17 unfinished analyses are solver outcomes: eight whose loosest accepted test was `NormDispIncr` 1e-5, seven still on 1e-6, two killed at 180 s. They concentrate at 0.35 g and on the uncracked shell, the cracked shell, and the X-strut. Rigid and w-lock finished every row. That pattern is not yet a proof that the softer models are less physical. A softer model can simply be harder to integrate. Separately, a finished row can still be the wrong physical model: unconfined web, elastic upper wall, elastic diaphragm beam, fishbone, and elastic-period damping.
4. **Evidence.** The 17-row table in the source map. `MinMax`, hinge layout, `FACTORS`.
5. **Weak answer.** "Nonconvergence means the building collapsed in that record." The integrator stopped. Collapse is a structural interpretation the journal does not make.
6. **Follow-up.** Why did the count move from 577 to 588 without rerunning the rigid rows?
7. **Defence.** The factor correction changed X-strut and w-lock only. 363 rigid, uncracked, and cracked rows were kept. 242 rows were rerun. 363 + 242 = 605. Four of the new X-strut runs did not finish. The net moved from 577 to 588 because the new factors also changed which of the rerun rows converged. The 577 file is gone. The log is the record of that count.

### B-R3. Verification is not validation

1. **Tested.** The word the learner will misuse under pressure.
2. **Prerequisites.** The verification matrix.
3. **Answer.** Verification here is agreement of a code path with a hand formula, a patch test, an equilibrium check, or a stored journal. Validation would be a comparison with a measured building or a measured diaphragm. The repository does not contain that measurement. S8R against Timoshenko is two models. A high in-sample `R^2` is not validation either.
4. **Evidence.** The matrix file. Absence of a test directory of laboratory diaphragm results.
5. **Weak answer.** "CalculiX is the experiment." CalculiX is a discretisation of linear shell theory.
6. **Follow-up.** Which author-to-confirm mark would you refuse to bury in a paper?
7. **Defence.** `k = 5/6` for a shell, the hinge expression (A.9) until the PDF is checked, the hoop factor 0.10, the wall shear factor 0.5, and the use of 30 MPa as both characteristic and mean. Each one can move a stiffness or a hinge length. The paper should keep the mark.

### B-R4. A new study, labelled as new

1. **Tested.** Whether the candidate can propose work without rewriting the old result.
2. **Prerequisites.** B-R1.
3. **Answer.** One honest extension is a single archetype forced to an alpha inside the sensitive band, with the same convergence rules, reported as a new numerical experiment. Another is a held-out record for the two-mass error, which this fit does not have. A third is a fibre-count or a confined-web rerun. None of these is a result of the present journal.
4. **Evidence.** The gap list in the dossier. `alpha_crit` from the anchor sweep. The in-sample design of `fit()`.
5. **Weak answer.** "I would retune `k` until the Timoshenko deflection matches S8R and then delete the confirm note." That hides the assumption the source asked the author to keep.
6. **Follow-up.** What stays reproducible if the 605 runs are not repeated?
7. **Defence.** The `K_d` cancellation, the factor arithmetic from the printed deflections, the journal count, and `check_suite.py`, which reads prints and does not call the solvers.

## How to use the bank

A first oral uses B-B1, B-B3, and B-U1. A mechanics oral adds B-U3, B-A1, and B-A2. A methods oral adds B-A3, B-A5, B-R2, and B-R3. The learner brings the file path for every number. A number that is only in an educational lab is introduced as a toy.

## Teaching readiness and remaining evidence gaps

Commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`. The label table is in `B-diaphragm-rom-seismic.md`.

Oral answers that survive this pass:

- 605 scheduled analyses, 588 converged, 17 unfinished. The 17 stay in the count.
- The web law is cover on both branches. That agrees with the behaviour. The branch is redundant. It is not, by itself, a mistyped confinement law.
- `MinMax` in OpenSees v3.8.0 does not reject the Newton step. A candidate who repeats the source comment has repeated the comment, and has not described the library.
- The CQC `R^2` of 0.71535230005656 is the best in-sample score of four closed forms on 44 dependent medians. It is not a validated predictor.
- The 0.35 g block is four archetypes because `_plan` sets `use_full = False`. It is not a full second Cartesian copy of the seven buildings.

A candidate who quotes the run-log `R^2` of 0.428, or the retry-log count of 577, as the current result has used a historical log. The journal and the JSON supersede those tails. The logs stay untracked.
