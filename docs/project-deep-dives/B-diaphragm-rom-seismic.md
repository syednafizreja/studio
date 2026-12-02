# Project B. Continuum-to-frame diaphragm verification

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

Status: source-level dossier. Evidence: `C:\Users\ASUS\diaphragm-rom-seismic` on `main` at commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911` (2026-12-01, "Draw the README as three living SVG boards"). `origin/main` matched that commit. The working tree was clean except two untracked logs, `results/nltha_matrix_retry.log` and `results/nltha_matrix_run.log`. A later read of those logs is recorded in the teaching-readiness section. They stay untracked. The 605-analysis matrix was not rerun. OpenSees and CalculiX were not executed. A read-only count of the stored journal was run on 2026-12-02.

Use `C:\Users\ASUS\diaphragm-rom-seismic`. The copy at `C:\Users\ASUS\ComputationalEngineering\diaphragm-rom-seismic` is the same remote at the older commit `7b4f892`. It is not this dossier.

Companion documents, all educational text, all distinct from the research source:

- `docs/project-deep-dives/B-diaphragm-source-map.md`
- `docs/project-deep-dives/B-diaphragm-mathematical-foundations.md`
- `docs/project-deep-dives/B-diaphragm-laboratory-sequence.md`
- `docs/project-deep-dives/B-diaphragm-viva-bank.md`
- `docs/project-deep-dives/B-diaphragm-verification-matrix.md`

## Project background

The repository asks how far a Timoshenko beam, an X-strut grid, or a rigid diaphragm sits from a CalculiX S8R continuum model of a shell floor, and when that stiffness error changes mid-span drift in a yielding reinforced-concrete wall-frame.

The public question on the README is that sentence. The repository also carries an older locked bay record, which the printed-record checks still read, including Et/(ET) ratios at a vault bay. The current layout section says Part C holds the wall-frame matrix. Teaching must not collapse those two layers into one claim. Whole-building carbon optimisation is explicitly not in this repository. It stays in ShellBench.

Zenodo DOI printed in the README: 10.5281/zenodo.24598960.

## Layer 1. Intuitive understanding

**The problem.** Floors are often assumed to be rigid disks, so every column in a storey sways by the same amount. A thin or long floor can deform in its own plane. The columns then do not share the storey shear in the way the rigid model predicts.

**Why it matters.** A model that is too stiff in the floor can pull load onto the wrong frame, or hide a local drift. A model that is too flexible can do the opposite.

**The system.** A vault bay with a stiffness. A frame with a stiffness. The ratio of those stiffnesses decides whether the frame even notices the floor model.

**Quantities.** In-plane deflection, diaphragm stiffness `K_d`, frame stiffness `K_f`, their ratio `α`, inter-storey drift, a buckling or a fibre-section state in the later nonlinear model.

**Without a model.** Every floor is a rigid disk because the software default says so.

**Smallest demonstration.** Two springs in series, or a floor spring beside a frame spring. Halve the floor spring. If the frame spring is much softer, the sway barely changes. If the two springs are comparable, the sway changes. That is the plateau idea, before any shell element.

Studio does not yet contain this picture. A later module may add a two-spring experiment. It is not one of the forty rooms.

## Layer 2. Undergraduate foundations

- A diaphragm is the horizontal system that distributes lateral load to the vertical system.
- Rigid means one kinematic constraint. Flexible means the diaphragm has its own deformation degrees of freedom.
- Extensional stiffness and shear stiffness are different. A floor can be stiff in one and softer in the other.
- A deep beam carries load by bending and by shear. The Timoshenko formula keeps both.
- A fibre section is a beam cross-section split into small areas, each with a uniaxial stress. It is not a solid finite-element model of the joint.
- A ground motion is a history of acceleration. A response spectrum is a peak-response curve. This project uses histories for the wall-frame matrix.
- CQC is a rule for combining modal peaks when modes are not independent. It appears here as a fitted error law, after the learner can combine two modes by SRSS by hand.

Units: N and m in the Timoshenko function's docstring, millimetres when a deflection is printed that way, drift as a ratio or a percent. The README mixes these on purpose because different files do. The learner names the unit at each quotation.

## Layer 3. Mathematical formulation

From `partA_mechanics/reduced.py`, the mid-span deflection of the diaphragm idealisation is

`d = 5 q L^4 / (384 E_t D^3 / 12) + q L^2 / (8 k G_t D)`

with `k = 5/6`, and

`K_d = q L / d`

The docstring says `K_d` is independent of `q`. That is true because `q` scales `d` linearly, so it cancels. The learner should show that cancellation on paper.

Symbols, as the file uses them:

| Symbol | Meaning | Unit in the docstring |
| --- | --- | --- |
| `L` | Span | m |
| `D` | Depth of the diaphragm beam | m |
| `E_t` | Extensional rigidity from the shell cell | N/m |
| `G_t` | Shear rigidity from the shell cell | N/m |
| `q` | In-plane line load | force per length |
| `k` | Shear coefficient | dimensionless |
| `d` | Mid-span deflection | m |

**Assumptions.** Simply supported deep-beam kinematics. `E_t` and `G_t` already summarise the shell cell. Linear elasticity of this idealisation. The file says `k = 5/6` is the rung-2 value and is marked author to confirm for a shell diaphragm.

**Boundary conditions.** The formula assumes the supports of that textbook beam. The continuum model has the supports of the shell cell, which are a different statement. The comparison is exactly about that difference.

**Numerical example.** Choose any positive `q`, `L`, `D`, `E_t`, `G_t`. Compute `d` twice, at `q` and at `2q`. `K_d` matches. That example does not need the repository's millimetre results.

**Coupling.** `α = K_d / K_f`. The README's anchors for three frames sit at 66.558, 57.722, and 28.861. At those values, halving `K_d` changes the recorded shear share or peak inter-storey drift by 0.01329228%, 0.015275881%, and 0.02977328%. The band where a 50% spring error exceeds a 5% shift is between `alpha_floor = 0.0007450520540906048` and `alpha_crit = 0.04429227676355003`. The largest such shift in the sweep is 12.878585% at `α = 0.01`.

Those floats are in `results/coupling_threshold.json`: the three `shift_half_pct` values sit on anchors 66.558, 57.722, and 28.861, and `peak_half.alpha` is 0.01. The same file stores the current building factors, X-strut 0.88699471 and w-lock 2.39952438. The sweep CSV was not re-opened. A studio that quotes a float not in the JSON must open the CSV.

**Where the formula is valid.** A linear deep beam with the stated supports. It is not valid as a cracked, yielding, or geometrically nonlinear diaphragm. The nonlinear study applies stiffness ratios to a frame model. That step is an additional assumption and is part of Layer 6.

## Layer 4. Small implementation

Implement `timoshenko_midspan` and `kd_timoshenko` in Python from the formulae above. Tests:

- `K_d` at `q` and at `2q` agree to a tight tolerance.
- Doubling `E_t` and `G_t` does not double `K_d` in a way the learner failed to predict. The learner writes the expected direction: a stiffer diaphragm deflects less, so `K_d` rises.
- A non-positive input raises, as the source does.

No CalculiX. No OpenSees. Plot `d` against `E_t` for fixed shear rigidity, and say which term dominates.

## Layer 5. Engineering software

| Tool | Role in this repository | Hidden assumption to look for |
| --- | --- | --- |
| CalculiX S8R | Continuum shell reference for the bay | Linear shell theory in the audit, mesh, support fixity. The audit script reads printed files and, as the README says, does not rerun CalculiX |
| OpenSeesPy | Fibre wall-frame, pushover, cycles, and the time-history matrix | Fibre discretisation, uniaxial concrete and steel laws, diaphragm idealisation as a stiffness multiplier, damping, integrator |
| Python | Coupling sweep, spectrum, and the error law | `coupling_regime.py` builds the three-frame model at a chosen `K_d` and records shear share and interstorey drift at roof drifts 0.5% and 1.0%. `error_law.py` scores closed-form predictors. It does not fit a free regression coefficient |

**Failure.** `check_suite.py` reads prints. A disagreement there is a changed file, not a new analysis. `check_nonlinear_frame.py` rebuilds a column section, a 20 kN elastic check, and periods. A failure there is an OpenSees or a section problem. The README says it does not rerun the pushovers. `run_nltha_matrix.py` is the long run. The current journal has 588 of 605 analyses converged. A converged count below 605 is the recorded outcome, not an accident to hide. The earlier journal had 577 of 605. That figure is obsolete. The register states which file each count comes from.

**Two different frames.** `rc_frame_nonlinear.py` is the ShellBench anchor: three transverse frames, spans 7.2, 6.6 and 7.2 m, storeys 4.55, 3.6, 3.6 and 3.6 m, columns 600 mm, C40, `Concrete02` and `Steel02`, `forceBeamColumn` with Lobatto integration at five points, and a `twoNodeLink` spring for `K_d`. `wall_frame_nltha.py` is the seismic matrix: fishbone plans, C30/37 numbers, zero-tension `Concrete01`, `dispBeamColumn` plastic hinges, and an `elasticTimoshenkoBeam` diaphragm. Do not describe them as one model.

**Wall-frame fibres, as written.** Cover concrete is `Concrete01` with `fpc = -30e3` kN/m², peak strain −0.002, residual −6e3 kN/m² at strain −0.005, and zero tension. Column and wall-boundary cores use `mander()` from the anchor file, then the same 0.20 residual ratio. A parallel elastic material of `1e-4 Ec` keeps a tangent. `MinMax` is wrapped at strain ±0.05. The source comment says a trial past that strain fails the step. OpenSees tag v3.8.0 does not do that. See the teaching-readiness section. Steel is `Steel02` at `fy = 500e3` kN/m², `E = 200e6` kN/m², `b = 0.01`. Column concrete is a 6 by 6 grid on a 450 mm square, with 8 bars of 20 mm. The wall web is 16 by 4 and is tagged `cover` even inside the cover thickness. Only the 600 mm boundary zones receive `wallcore`. The web assignment that looks like a confinement test sets the law back to `cover`. That is the source, not a confined web. Upper wall storeys have no fibre hinge. The clear span is an elastic section on the origin tangent. Beams in this model are rotational springs of `0.5 E I`, not fibre beams.

## Layer 6. Workflow

As the README's run section and layout support:

1. Shell cell and Timoshenko idealisation (`partA_mechanics`).
2. Recorded bay, cross, diagonals, stress-line ribs (`partB_generator`).
3. Stiffness audit against the printed CalculiX results (`diaphragm_audit.py`).
4. Nonlinear fibre frame (`rc_frame_nonlinear.py`): gravity, pushover, cycles.
5. Coupling sweep (`coupling_regime.py`): where a stiffness error moves the frame.
6. Wall-frame time history (`wall_frame_nltha.py`, `run_nltha_matrix.py`) under the eleven records the README names.
7. Error law (`error_law.py`) and figures from result files only.

`partD_optimise` and `explorer` are absent. Do not assign them.

These are different models. Do not collapse them into one "diaphragm analysis".

| Object | What it is in this repository |
| --- | --- |
| Continuum diaphragm | CalculiX S8R shell of the bay. Linear audit against printed results. The audit script does not rerun CalculiX |
| Simplified diaphragm | Timoshenko beam in `reduced.py`, and the X-strut grid calibrated to cell rigidities. `k = 5/6` is marked for confirmation |
| Fibre-section wall-frame | OpenSeesPy `Concrete` and `Steel` fibres on beam-column elements. This is not a solid model of the joint |
| Reduced-order use in the building | A stiffness multiplier on that frame: rigid, uncracked S8R, cracked S8R, X-strut, or w-lock. The multiplier is not a new shell mesh |
| Linear workflow | The shell audit and the elastic frame checks |
| Nonlinear workflow | Pushover, cycles, and the 605-run time-history matrix |

The −51.75% print is a continuum comparison of the w-locked shell with the Timoshenko beam. It is not the nonlinear time-history error, and it is not the factor 2.39952438 applied to the frame.

The seven archetypes are built in `archetypes()`: `bare_3s` (3 bays, 3 storeys, no walls) and dual plans `dual_L2_3s`, `dual_L2_6s`, `dual_L3_3s`, `dual_L3_6s`, `dual_L4_3s`, `dual_L4_6s`. Bay length is 6.0 m, width is 18.0 m, storey height is 3.3 m. Walls stand only on the two short ends. The eleven records, scale factors, and Vs30 values are the rows of `data/ground_motions/records_metadata.csv`. Natural PGA in that file runs from 0.201742 g to 0.531720 g. Design scale factors at 0.25 g run from 0.811454 to 2.245325. The 0.35 g factor of each record is 1.40 times its 0.25 g factor. The candidate pool under `data/ground_motions/candidates/` is gitignored. On this disk, each of the eleven `sha256_asc` values matched one JSON sidecar. A fresh clone does not contain those sidecars. The original ASC text is not in git.

## Layer 7. Verification and validation

**Verification recorded in the README table.** Column yield-moment relative error 1.043e-4. Elastic base-shear relative error 2.457e-9. Timoshenko independence of `q`, once the learner's test exists. Printed-record checks: ten of them, not a rerun of CalculiX.

**Convergence.** The stored journal and the full CSV each have 605 rows and 588 with `converged` true. The 17 failures are 8 at `NormDispIncr 1e-5`, 7 at `NormDispIncr 1e-6`, and 2 at `timeout 180s`. None of the 17 is rigid or w-lock. Six are uncracked S8R, seven are cracked S8R, and four are X-strut. `results/nltha_coverage.json` records the same 588. This count was read from the files. The analyses were not rerun.

**Why an older page says 577.** `LOG.md` and an older paragraph of `docs/handoff.md` record a finished journal of 577 of 605, after a first pass of 500 converged rows and a retry. The site CV copied that sentence in commit `751256d` (577 converged, 95.37%). A later pass kept the 363 rigid, uncracked, and cracked rows and reran the 242 X-strut and w-lock rows. The journal then had 588 of 605, which is 97.19%. The site CV was updated in commit `849b4fa`. An even earlier resume note in `docs/decisions.md` says 444 of 605. That was an incomplete journal. Teach 588. Mention 577 only as the previous stage of the same 605 keys.

The README also says the ±1.5% reversal did not finish and ±2.0% was not run. The factor `ν` is not applied. Those sentences are about a different sensitivity, not about the 17 failed time-history rows.

**Mesh.** The bay record discusses mesh ratios. This pass did not open the mesh files. A mesh claim beyond the README is outstanding.

**Validation.** No laboratory diaphragm test is cited in the portions read. Agreement between S8R and a hand formula is verification of the idealisation against the continuum model, or the reverse. It is not validation against a building.

**Sensitivity.** The coupling sweep is the sensitivity of drift and shear share to `α` and to a stiffness error.

## Layer 8. Research interpretation

| Item | Reading |
| --- | --- |
| Question | How far are the reduced diaphragms from the S8R reference, and when does that error change drift in the yielding wall-frame? |
| Gap | A rigid-diaphragm flag is cheap and can be wrong, and the error's importance depends on `α` |
| Hypothesis | The README argues from a computed threshold rather than from a single pre-registered sentence in the portion read. Do not invent a hypothesis id |
| Independent variables | Diaphragm idealisation, rise, `α`, archetype, record |
| Dependent variables | Stiffness error, shear share, drift, a CQC fit |
| Baseline | Free S8R, and the rigid frame, depending on the comparison. The sentence must say which |
| Contribution | A map from diaphragm modelling error to frame response, with a region where the frame is insensitive |
| Limits | This moment frame sits on the plateau (`α` about 29 to 67). An elongated plan or a stiff perimeter bay can leave it. H1 on the ribbed vault stays open, as the README says |
| Alternative | A different shear coefficient `k`, a cracked shell, or a record set with a different spectrum could move the errors. The README already reports some cracked-shell error changes |

The ductility-adjusted two-degree-of-freedom CQC score in `results/error_law_fit.json` is `R^2` 0.71535230005656 and RMSE 11.423719738844271 percentage points on 44 medians. The elastic suite-mean CQC score in the same file is `R^2` 0.5820184473962993 and RMSE 13.843064991718975. The code-spectrum score is 0.4855607163979989. The appendage score is negative, −33.60497229330412. These are in-sample scores of closed-form predictors against the same 44 medians. There is no held-out set. The ductility factor is the median peak steel strain of the uncracked reference runs, divided by 0.0025, and it is taken from the same matrix. That is not independent predictive validation. The README rounds the chosen score to 0.715 and 11.42 percentage points.

## Layer 9. Reproduction and extension

**Reproduce without the matrix.** The `K_d` cancellation test. Then `python partE_validation/check_suite.py`, which the README says does not call CalculiX or OpenSees.

**Reproduce with OpenSees, still short of 605 runs.** `check_nonlinear_frame.py` and `check_nltha_engine.py`, as the README distinguishes them from the full matrix.

**Extend.** Change `k` in the hand formula and report `K_d`. That is a defensible sensitivity because the source marks `k` for confirmation. Do not retune `k` to hit a printed deflection and then drop the note.

**Disagreement.** If a printed percentage does not match `results/diaphragm_stiffness_audit.csv`, the CSV wins, and the dossier is corrected. This pass trusted the README's statement that those percentages are the printed errors in that file.

## Layer 10. Publication and defence

The manuscript path is `paper/main.tex`, named in the README, with `paper/audit/FACTS.md`. A student paper that repeats the study is a reproduction. A student paper that adds a bay outside the plateau, with the same verification habits, is an extension. Either one states that 17 analyses did not converge and that validation against a physical diaphragm was not part of the work opened here.

The oral must keep two different comparisons apart. The printed −51.75% is the w-locked shell deflection against the Timoshenko beam, 0.00841 mm against 0.01743 mm, as `docs/decisions.md` records it. The building multiplier against free S8R is 2.39952438, not 0.48. The plateau sentence is a third comparison: halving `K_d` at alpha about 29 to 67 moves this frame by a few hundredths of a percent. None of those sentences means "diaphragm modelling does not matter".

## Limitations

Linear shell audit versus a nonlinear frame that receives stiffness ratios. One shear coefficient under confirmation. A specific record set. No carbon optimisation. The locked bay text and the current Part C description serve different readers inside one README. Quote the layer you mean.

## Professor-level questions

### Card B-1. The plateau

1. **Tested.** Whether the learner understands that a large diaphragm-stiffness error can have a small drift consequence.
2. **Prerequisites.** S-6, S-7, the two-spring exercise.
3. **Model answer.** If `K_d` is already many times `K_f`, the storey drift is controlled by the frame. Halving `K_d` barely moves the drift. The README's anchors sit in that region. The same relative error matters when `α` is near the reported band around 0.01 to 0.04.
4. **Justification.** Two springs. The softer spring takes the displacement. The cancellation in `K_d = q L / d` is a separate, supporting derivation.
5. **Weak answer.** "The rigid diaphragm assumption is always acceptable", or "a 50% stiffness error always means a 50% drift error".
6. **Follow-up.** Give a building for which you would refuse the plateau argument.
7. **Defence.** An elongated plan or a stiff perimeter bay, which the README names. Offer the two-spring calculation with `α` inside the sensitive band.

### Card B-2. Verification and the matrix

1. **Tested.** Whether the learner knows what was rerun.
2. **Prerequisites.** RP-2, the README run section.
3. **Model answer.** `check_suite.py` checks printed records and does not call CalculiX or OpenSees. The 588 of 605 figure is the `converged` column of the stored journal. The check suite does not recompute it. A passing check suite does not mean the learner reproduced every ground motion. An older CV line of 577 is the previous journal, before the X-strut and w-lock rows were rerun.
4. **Justification.** The README's separation of commands, plus the row count in `results/nltha_matrix_journal.csv` recorded in the evidence register. The solver was not rerun for that count.
5. **Weak answer.** "The tests prove the time-history results."
6. **Follow-up.** What would you rerun if you changed a fibre material, and what would be insufficient?
7. **Defence.** The section check and the affected analyses. Re-reading a CSV after changing a material, without rerunning, would certify a stale file.

### Backlog stems

Derive the `q` cancellation. Explain CQC in one dimension with two modes. What an S8R element constrains. Why a failed analysis must stay in the count.

## Beginner-to-research pathway

Each module below is a teaching plan. A block marked Educational is not a claim that the repository runs that exercise. The practical output is what the learner should be able to show. Professor questions live in the viva bank.

### A. High-school mathematics and physical intuition

Prerequisites: none. Beginner: a floor is a horizontal plate; a push at the edge has to reach the stiff walls. Undergraduate: similar triangles and a spring `F = k u`. Advanced: two springs in series and in parallel, and which one moves. Hand calculation: springs 100 N/mm and 1 N/mm in series; the soft spring takes almost all of the displacement. Python: plot displacement against the soft-spring stiffness. Software: none. Picture: two springs. Assessment: say which spring controls the sway. Output: a labelled sketch. Educational.

### B. Essential undergraduate mathematics

Prerequisites: A. Beginner: a straight line through data, and a square residual. Undergraduate: matrix multiplication, a 2 by 2 eigenvalue, a logarithm. Advanced: why `R^2 = 1 - SS_res/SS_tot` can be negative. Hand calculation: `R^2` of the points (0, 0), (1, 1), (2, 3) against the line `y = x`. Python: the same with NumPy. Software: none. Picture: residual arrows. Assessment: compute RMSE by hand. Output: three residuals. Educational. The repository's `R^2` is this definition, applied later to 44 medians.

### C. Engineering mechanics and statics

Prerequisites: A and B. Beginner: a building stands because every cut has balancing forces. Undergraduate: `sum F = 0` and `sum M = 0`. Advanced: a free-body diagram of one storey, with shear from the walls and from the frames. Hand calculation: a 100 kN storey shear split 70/30. Python: check the split sums to 100. Software: none. Picture: arrows on a one-storey frame. Assessment: draw the free body before any software. Output: a free-body diagram. Educational, and the same equilibrium idea as `static_lateral`.

### D. Mechanics of materials

Prerequisites: C. Beginner: a stick stretches, bends, and shears. Undergraduate: `sigma = E epsilon`, `V = k G A gamma`, `M = E I kappa`. Advanced: curvature `phi` and strain `epsilon = epsilon_a - phi y`. Hand calculation: a 450 mm square, `E = 33 GPa`, axial strain 0.0001, force `E A epsilon`. Python: the same. Software: none. Picture: a rectangle of fibres. Assessment: units of `E I` in kN m². Output: one stress and one force. This strain rule is what `section_equilibrium` implements.

### E. Structural analysis

Prerequisites: D. Beginner: a beam on two supports sags in the middle. Undergraduate: `d = 5 q L^4 / (384 E I)` for bending, plus a shear term. Advanced: the Timoshenko element with `phi = 12 E I / (k G A L^2)`, which `beam_on_springs` assembles. Hand calculation: flat-plate numbers from the docstring, any positive `q`, show `K_d` unchanged at `2q`. Python: `timoshenko_midspan`. Software: none yet. Picture: bending deflection and shear deflection drawn separately. Assessment: the cancellation. Output: one `K_d`. This is the repository formula.

### F. Structural dynamics

Prerequisites: E. Beginner: a mass on a spring keeps moving after the push stops. Undergraduate: `m u_ddot + c u_dot + k u = -m a_g`. Advanced: period `T = 2 pi sqrt(m/k)`, damping ratio 0.05, Rayleigh `a0` and `a1` matched at `T1` and `T3` as in `rayleigh_committed`. Hand calculation: `T` for `m = 1`, `k = 4 pi^2`, which is 1 s. Python: a one-step central difference is Educational and is not the repository integrator. Software: none. Picture: a decaying sine wave. Assessment: double the mass and state the new period. Output: one period.

### G. Earthquake engineering

Prerequisites: F. Beginner: the ground moves and the building lags behind. Undergraduate: a response spectrum is the peak of many oscillators. Advanced: EN 1998-1 Type 1 soil B as coded in `ec8_se`, with `S = 1.2`, `TB = 0.15 s`, `TC = 0.50 s`, `TD = 2.0 s`, and `eta = sqrt(10/(5+xi))`. The clause text is marked for the author to confirm. Hand calculation: plateau `Se = ag * 1.2 * 2.5` at 5% damping, `ag = 0.25 g`, so 0.75 g. Python: `ec8_se` on three periods, only after the learner can do the plateau by hand. Software: read one row of `records_metadata.csv`. Picture: the code spectrum and one record spectrum, once the learner has both arrays. Assessment: say what a scale factor multiplies. Output: the plateau value. The 0.75 g number is the formula in the source, not a new measurement.

### H. Matrix methods and numerical linear algebra

Prerequisites: B and E. Beginner: many springs become one table of stiffnesses. Undergraduate: `K u = F`, and a generalised eigenproblem `K phi = lambda M phi`. Advanced: why a rigid-floor constraint can make a sparse eigensolver fail, which is why `periods()` falls back to `-fullGenLapack`. Hand calculation: a 2 by 2 spring system. Python: `numpy.linalg.solve`. Software: none. Picture: the sparsity pattern of a three-node beam. Assessment: spot a singular `K`. Output: one solved displacement.

### I. Finite element fundamentals

Prerequisites: H. Beginner: cut the floor into patches and ask each patch how it stretches. Undergraduate: an 8-node quadrilateral, reduced integration, the S8R name. Advanced: the virtual-work membrane test in `membrane_stiffness`, three affine strains, reactions over area. Hand calculation: a single bar `K = EA/L`. Python: that bar. Software: read `_deck` and name `*ELEMENT, TYPE=S8R`. Picture: a 2 by 2 mesh with boundary nodes marked. Assessment: say what is imposed and what is free. Output: a sketch of the patch test. The deck writer is the repository. A new mesh study would be new work.

### J. Continuum diaphragm modelling

Prerequisites: I and E. Beginner: a vault is a curved plate, so vertical movement changes the in-plane stiffness. Undergraduate: `Et` and `Gt` from the cell, then the deep-beam formula. Advanced: free `w` inside the bay versus `w = 0` everywhere, which is the w-lock comparison, 0.02018 mm against 0.00841 mm on the recorded prints. Hand calculation: stiffness ratio `0.02018/0.00841`. Python: that division. Software: do not rerun CalculiX. Read the audit row. Picture: the vault with and without vertical arrows. Assessment: separate the −51.75% print from the factor 2.39952438. Output: both numbers, with the two reference deflections named.

### K. Fibre-section mechanics

Prerequisites: D. Beginner: the cross-section is many small sticks, some concrete and some steel. Undergraduate: `N = sum sigma A`, `M = sum sigma A y`. Advanced: the actual grids, the zero-tension law, the Mander core, and the web that stays unconfined. Hand calculation: two fibres, the educational section in the laboratory file. Python: `section_equilibrium` logic on those two fibres, not a call to OpenSees. Software: later, `yield_column` if OpenSees is available. Picture: the 6 by 6 grid and the eight bars. Assessment: explain why `N = 0` still needs a search on curvature. Output: one yield moment for the toy section, labelled Educational.

### L. OpenSeesPy foundations

Prerequisites: H and K. Beginner: the library keeps nodes, elements, and a load, and the script asks it to solve. Undergraduate: units kN, m, s. A file of accelerations in g is multiplied by 9.81. Advanced: `dispBeamColumn` versus `forceBeamColumn`, Gauss-Legendre versus Lobatto, `equalDOF` versus a stiff beam. Hand calculation: convert 30 MPa to kN/m², which is −30000 in the cover law. Python: a one-element elastic cantilever, Educational, checked against `3 E I / H^3`. Software: that cantilever in OpenSees only when the environment already has OpenSeesPy. Picture: node numbers on one storey. Assessment: name the unit system before reading a force. Output: one hand stiffness and, if the library is present, one matching eigenvalue or static displacement.

### M. Nonlinear time-history analysis

Prerequisites: F, G, and L. Beginner: apply the ground acceleration step by step and keep the peak drift. Undergraduate: gravity first, then the transient. Advanced: HHT with the argument 0.9, Newton line search, `NormDispIncr` 1e-6 then 1e-5, step 0.02 s, batches of 10, substep down to 1/256, and a 180 s process cap. Hand calculation: how many 0.02 s steps sit in 1 s (50). Python: none that integrates the building. Software: read `run_nltha` and say what `converged` requires. Picture: a time axis with a step that failed and was cut in half. Assessment: a small residual on a partial record is not a finished analysis. Output: a one-page trace of one function call. This is the repository algorithm. The HHT update equations themselves are not written in the source. They are inside OpenSees.

### N. Simplified versus continuum comparison

Prerequisites: J and M. Beginner: a beam formula and a shell mesh can disagree, and the frame may or may not care. Undergraduate: percent error `(model - reference) / |reference|`. Advanced: the building multiplies `K_d` by 0.5, 0.88699471, or 2.39952438. It does not remesh the vault inside the time history. Hand calculation: `0.11915/0.13433`. Python: the same. Software: read `FACTORS`. Picture: four bars of `K_d`. Assessment: say which comparison each percentage belongs to. Output: a three-row table of the deflections 0.02018 mm, 0.01743 mm, and 0.00841 mm.

### O. CQC and response-error modelling

Prerequisites: F, G, and B. Beginner: two modes can peak together or at different times. Undergraduate: SRSS adds the squares. CQC also uses a correlation. Advanced: Der Kiureghian `rho_ij` at `zeta = 0.05` in `_rho_cqc`, the 2 by 2 matrices in `_cqc_midspan`, and the four scores in `error_law_fit.json`. Hand calculation: `rho = 1` when the two frequencies are equal. Python: `_rho_cqc` on `wi = wj`. Software: do not rerun `fit()`, because that function overwrites the JSON. Picture: predicted percent against observed percent, with the line `y = x`. Assessment: say why this is an in-sample score. Output: the four `R^2` values copied from the JSON, each with `n = 44`.

### P. Verification and validation

Prerequisites: M and N. Beginner: a check can show that arithmetic matches, or that a building test matches. Those are different. Undergraduate: the verification matrix. Advanced: name one check that was recorded and one that was not. Hand calculation: 588/605 to two decimals, 97.19%. Python: the journal count, read-only. Software: `check_suite.py` does not call the solvers. Picture: a matrix with a column "evidence on file". Assessment: refuse the sentence "the tests prove the time histories". Output: three rows of the matrix in the learner's own words.

### Q. Reproducible research implementation

Prerequisites: P. Beginner: another person needs the same files, the same commit, and a statement of what was not rerun. Undergraduate: a journal that resumes by key and writes failures as well as successes. Advanced: why the 577 file is gone and the log is the only record of that count. Hand calculation: 363 kept rows plus 242 rerun rows equals 605. Python: none that writes the journal. Software: read `_done_keys`. Picture: a timeline of 444, 577, and 588. Assessment: quote the file that is authoritative today. Output: that timeline on one page.

### R. Manuscript development and technical defence

Prerequisites: Q and the viva bank. Beginner: a paper states a question, a method, a number, and a limit. Undergraduate: the facts lock is the number source for `paper/main.tex`. Advanced: separate a reproduction from an extension, and do not copy the manuscript's sentences into a new paper. Hand calculation: none. Python: none. Software: open `paper/audit/FACTS.md` before quoting a median. Picture: the oral board with the three comparisons written as three lines. Assessment: a ten-minute defence of one card in the viva bank. Output: a defence note that cites a file for every number.

## Research extensions

- Confirm `k` against a shell reference and write the result either way.
- One archetype with `α` forced into the sensitive band, clearly labelled as a numerical experiment.
- Open `FACTS.md` before quoting any figure past the README.

## Publication pathway

Use the repository's manuscript as the specimen of structure, not as text to copy. A reproduction note can be an assignment. A submission needs a new comparison or a confirmed discrepancy, plus the data statement and the unfinished-run count.

## Source materials inspected

Commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`. Read in full, or through the functions named in the source map: `partC_building/wall_frame_nltha.py`, `error_law.py`, `run_nltha_matrix.py`, `ground_motions.py` through the suite-factor function, `rc_frame_nonlinear.py` including the pushover after `_lateral_pattern`, `diaphragm_audit.py` row builders, `coupling_regime.py` through `alpha_crit_from_rows`, `partA_mechanics/reduced.py`, and `partA_mechanics/plate_fe.py` through `shell_membrane_stiffness`. `check_nltha_engine.py` and `check_suite.py` were read and not executed. `partB_generator/reproduce_bay.py` and `stress_rib.py` were opened. Result files: the journal, counted against the planner; `nltha_coverage.json`; `error_law_fit.json` including the 44 points; `nltha_rom_errors.csv`; `gm_spectrum_check.json` scalars; `records_metadata.csv`; the eleven stored series hashes and the local sidecars. History: `LOG.md`, `docs/handoff.md`, `docs/decisions.md`, and the two untracked logs.

OpenSees tag v3.8.0 was read for `MinMaxMaterial.cpp`, `HHT.cpp`, and the `Domain::setRayleighDampingFactors` signature. The Rayleigh HTML page returned 404. The installed package on 2026-12-02 is OpenSeesPy 3.8.0.0. No solver, no `fit()`, and no audit rewrite was run for this section.

The gitignored archive `results/archive/nltha_matrix_journal_p3_2a.csv` is on this disk and has 444 converged rows of 605. It is not in a fresh clone. The 577-row journal file is not on disk. Its count lives in `LOG.md` and in the retry log.

## Teaching readiness and remaining evidence gaps

This section is the classification for the six Project B notes. Companion files point here. The research tree was not modified. Academy exercises in the laboratory sequence are pedagogical unless a module says it reproduces a stored arithmetic identity.

### Source integrity

On 2026-12-02 the authoritative checkout `C:\Users\ASUS\diaphragm-rom-seismic` was branch `main` at `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`, level with `origin/main`. `git diff` against that commit was empty. The only working-tree entries were the untracked logs `results/nltha_matrix_run.log` and `results/nltha_matrix_retry.log`. No tracked source file changed after the previous audit.

### The 605 analyses

`run_nltha_matrix._plan` sets `use_full = False`. At 0.25 g the product is 7 archetypes × 11 records × 5 models = 385. At 0.35 g the product is the four `BOUNDING` names × 11 × 5 = 220. The sum is 605. The five models are `rigid`, `s8r_uncracked`, `s8r_cracked`, `rom_xstrut`, and `rom_wlock`. A read-only comparison of the journal keys with that product found 605 unique keys, no duplicate, no missing key, and no extra key.

| Group | Scheduled | Converged |
| --- | --- | --- |
| 0.25 g, all 7 archetypes | 385 | 381 |
| 0.35 g, `bare_3s`, `dual_L2_3s`, `dual_L4_3s`, `dual_L4_6s` | 220 | 207 |
| `rigid` | 121 | 121 |
| `rom_wlock` | 121 | 121 |
| `rom_xstrut` | 121 | 117 |
| `s8r_uncracked` | 121 | 115 |
| `s8r_cracked` | 121 | 114 |
| All rows | 605 | 588 |

The intensity split of the 17 failures is 4 at 0.25 g and 13 at 0.35 g, which is how 381 and 207 are obtained. The omitted 0.35 g archetypes are `dual_L2_6s`, `dual_L3_3s`, and `dual_L3_6s`. Cracked ROM names are not in `MODELS` and are not in the journal. A resume skips keys already stored. The journal has no retry column. The run log ends at 500 converged and an error-law score on 37 points. The retry log ends at 577 converged and a score on 44 points. Those tails are older than the journal and older than `error_law_fit.json`.

### Fibre sections

The findings are written out in the mathematical foundations, section 9. Short classification:

| Item | What it is | Effect on the reported comparison |
| --- | --- | --- |
| Cover `Concrete01`, zero tension | The law the file states. `FCTM` and `ETS` are unused by it | No tension stiffening. Absolute drift can be larger than a tension-stiff model |
| Mander core, and Mander wall boundary | The helper in the anchor file, with wall-frame `fyh` and `fc`, and the anchor hoop diameter 10 mm | Confinement of core and boundary only. Ratios evaluated from the formulas are in the foundations note. They are not journal outputs |
| `Steel02` | The OpenSees law, parameters in the source | Kinematic hardening is the library's |
| Column 6 by 6 | Centroid test. Outer 75 mm cell tagged cover against a 40 mm cover | Coarse cover. A refined grid is a sensitivity study |
| Web 16 by 4, both branches `cover` | Agrees with the unconfined-web behaviour. The second assignment is redundant | Web is unconfined. Relative diaphragm rankings share this wall. Absolute wall drift inherits it |
| 600 mm boundaries | 4 by 4. End cover of 40 mm falls inside the first cell and is tagged `wallcore` | A thin end cover is missing. A cell-intersection tag is the sensitivity |
| `_lump_uniaxial` | Areas at one `y` and one material move to `z = 0`. In-plane `N` and `M` are unchanged by the docstring's argument | Valid for this fishbone. Biaxial bending is outside the model |
| Bars added, concrete area kept | Usual fibre idealisation, stated by reading the generator | Small for flexure, larger for axial. Subtracting bar area is the sensitivity |
| Upper wall storeys elastic | Source comment: an upper fibre hinge lost its tangent | Absolute drifts inherit it. The same wall mesh is used across diaphragm models |
| Beam spring `0.5 EI` and factor 12 | Only the 0.5 is marked. Factor 12 is far-end fixed. `6 EI/L` would be the symmetric-rotation alternative | Unresolved modelling choice. A one-bay spring comparison is the sensitivity. It is not yet a proven defect |
| `MinMax` ±0.05 | Comment says the step fails. OpenSees v3.8.0 zeroes the stress and returns success | Do not teach the comment as the library. A one-fibre return-code check is the sensitivity. It was not run here |
| Anchor `Concrete02` | A different frame, different geometry, different pushover | Keep it out of the wall-frame sentences |

None of these rows was re-analysed. None is labelled a bug except where the comment and the v3.8.0 source disagree about MinMax, and that disagreement is a documentation fact. The research source was left unchanged.

### Solver

The code requests HHT 0.9, Rayleigh `(a_M, 0, 0, b_K)`, Newton line search with `-tol` 0.8, `NormDispIncr` 1e-6 then 1e-5, substeps to `dt/256`, and a 180 s process kill. OpenSees v3.8.0 implements the one-argument HHT call as `gamma = 0.6`, `beta = 0.3025`, equilibrium at `t + 0.9 dt`. The analyst still has to confirm period elongation on this building, the yielded damping ratio, and that the journal's historical library matches 3.8.0. This pass confirmed the installed package and the tag. It did not confirm the November process.

### Ground motions

Record source in the project text is ESM 3.0. Sidecars on this disk match the eleven metadata hashes, name CC-BY 3.0 IT, and store manual processing attributed to Paolucci et al., 2011. Sampling is 0.005 s. Durations and component codes are in the source map. Scaling is individual log-MSE, a suite factor, and exactly 1.40 from 0.25 g to 0.35 g. `gm_spectrum_check.json` stores a passing spectrum check. This pass did not recompute spectra and does not claim to have validated spectral matching. A pedagogical sine pulse tests an integrator. A real record carries a station, a component, a sampling interval, processing, and a licence. `harmonic_benchmark` is the first. The eleven series are the second.

### CQC

Defensible claim: on the 44 stored medians, `two_dof_ductility` has the highest in-sample one-to-one `R^2`, 0.71535230005656, RMSE 11.423719738844271 percentage points. The observations share records, buildings, the 1.40 intensity scaling, and the uncracked runs that supply `mu`. Some medians use fewer than 11 pairs because a failed reference or a failed model drops the pair. That is a comparison of closed forms on this sample. It is not a validated predictive model. The next experiment is a held-out score in a new file. It was not run, because `fit()` would overwrite the authoritative JSON.

### Readiness

| Topic | Label | Why |
| --- | --- | --- |
| Diaphragm mechanics | READY WITH CAVEATS | Two-spring equilibrium and `alpha` are in the source and the coupling JSON. The plateau sentence is the three-frame anchor. Wall-frame alphas are a different set |
| Timoshenko reduction | READY WITH CAVEATS | The formula and the `q` cancellation are in `reduced.py`. `k = 5/6` remains author-to-confirm for a shell |
| S8R modelling | READY WITH CAVEATS | The deck writer and the printed deflections support the lesson. Mesh files were not opened, and CalculiX was not rerun |
| X-strut modelling | READY WITH CAVEATS | The panel factor 0.88699471 is the stored deflection ratio. Nine of eleven rung-4 rows sit outside 5% in the README statement. The old 1.1274 factor is history |
| Fibre sections | READY WITH CAVEATS | The generator, the lump, the cover web, and the MinMax library behaviour are now sourced. Member sizes, hoop diameter, and the beam factor 12 stay author-to-confirm or unresolved. Absolute strains are not a validated section test |
| Ground-motion processing | READY WITH CAVEATS | Headers, hashes, scales, and the stored spectrum scalars were inspected. Spectra were not recomputed. Original ASC text is absent from git. The clause citation is author-to-confirm |
| Nonlinear time-history analysis | READY WITH CAVEATS | The control flow is readable and the v3.8.0 HHT parameters are identified for the call the code makes. The journal's library pin is unknown. The campaign was not rerun |
| Convergence and retry logic | READY WITH CAVEATS | The journal product, the 17 keys, the resume rule, and the two log tails are enough to teach the accounting. A timeout is a process kill |
| CQC error modelling | READY WITH CAVEATS | Teach the algebra and the in-sample ranking. Do not teach a validated predictor |
| Statistical interpretation | READY WITH CAVEATS | Medians are over converged pairs. Records repeat across models and intensities. `n_pairs` falls below 11. Wilcoxon and the bootstrap are what `_write_errors` writes. They are not an independent sample of buildings |
| Verification and validation | READY WITH CAVEATS | The verification narrative is sourced. Experimental validation is absent, and the lesson says that in those words. The project is not a validated physical diaphragm study |
| Research publication interpretation | READY WITH CAVEATS | Quote commit `32c8121`, the journal 588 of 605, and the JSON score. Do not quote the run-log `R^2` 0.428 or the old 577 count as the current result. Author-to-confirm marks stay visible |

READY means a lesson can be written from the files without inventing a mechanism. READY WITH CAVEATS means the lesson is accurate when the limitation in the third column is said out loud. NOT READY was not the right label for these twelve topics after this pass. It remains the right label for any sentence that calls the work experimentally validated, calls the CQC score a predictive model, or calls a stored spectrum flag a spectrum recomputed by the reader.

### Freeze

Project B can be frozen as a source-level educational dossier at commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`, with the table above on the first page of any lesson pack. It cannot be frozen as a reproduction package that claims the 605 runs, the spectra, or `check_nltha_engine.py` were re-executed for the Academy. They were not.

### Outstanding

- `k = 5/6` for a shell diaphragm.
- EN 1998-3 (A.9), the hoop strain 0.10, the 0.5 wall-shear factor, 30 MPa used as both characteristic and mean, and the spectrum clause named in the source. Each stays author-to-confirm against the licensed PDF.
- Hoop diameter is `HOOP_D = 0.010` m inside `mander`, not a wall-frame constant.
- Beam spring factor 12, against the alternative `6 EI/L`.
- Mesh files.
- Original ASC text, and a spectrum recomputed from the stored samples.
- The OpenSeesPy build that wrote the November journal.
- A yielded-step damping check.
- A held-out CQC score in a new file.
- `partE_validation` scripts other than the two that were read.
- No laboratory diaphragm test is in the repository. Agreement with S8R is numerical verification against another model.
