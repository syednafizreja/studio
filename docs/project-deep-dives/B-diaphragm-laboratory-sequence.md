# Project B laboratory sequence

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

Each laboratory says whether it reproduces the study or only illustrates an idea. An illustration must not be written up as a result of the 605-run matrix. Do not install libraries for these exercises. Use an environment that already has them, or stop at the hand calculation. Do not call `error_law.fit()`. Do not start `run_nltha_matrix.py`.

The research checkout is `C:\Users\ASUS\diaphragm-rom-seismic` at `32c8121`. Read it. Do not edit it.

## Lab 1. Two springs

**Status.** Educational illustration. It is the plateau idea. It is not `coupling_regime.py`.

**Setup.** Spring A is the frame, `K_f`. Spring B is the diaphragm, `K_d`. They share the load in the series picture the dossier uses for a sway that has to pass through the softer spring. Also try them as two lateral springs side by side, which is closer to a wall and a frame.

**Hand work.** `K_f = 1` N/mm. Case 1: `K_d = 50`. Case 2: `K_d = 25`. Displacement of the pair in series is `F (1/K_f + 1/K_d)`. The change is small. Case 3: `K_d = 1`, then `K_d = 0.5`. The change is large.

**Python.** Plot sway against `K_d` from 0.01 to 100 at fixed `F` and `K_f`. Mark `alpha = 0.044` and `alpha = 60` on the axis. Those two numbers are the study's sensitive edge and a plateau anchor. The curve itself is the toy.

**Stop.** Do not claim the plot is the coupling sweep. The sweep pushes the three-frame anchor to roof drifts 0.5% and 1.0% and records shear share.

## Lab 2. A floor as a beam

**Status.** Reproduces the repository formula `timoshenko_midspan`. Does not reproduce the shell.

**Hand work.** Use the educational numbers in the mathematical-foundations note, section 17. Show `K_d` at `q` and at `2q`.

**Python.** Type the two terms. Assert they match `timoshenko_midspan` in `partA_mechanics/reduced.py` to a tight tolerance. Then set `k` to 1000 so the shear term nearly vanishes, and say which term you removed. That large `k` is a numerical switch, not a recommended diaphragm.

**Picture.** Draw bending deflection and shear deflection as two separate curves.

**Assessment.** State the unit of `K_d` (N/m) and the author-to-confirm mark on `k = 5/6`.

## Lab 3. One bay of frame, by hand

**Status.** Educational. The study's fishbone is not this bay.

**Setup.** One storey, height 3.3 m, two columns, a rigid beam. Lateral stiffness of one fixed-fixed column is `12 E I / H^3`. Two columns: `24 E I / H^3`.

**Numbers you may use.** Column 0.45 m square, `E = 33e6` kN/m², which is 33 GPa in the OpenSees unit system. `I = 0.45^4 / 12`. This `E` is a teaching modulus consistent with the order of the concrete modulus in the file. Check the constant named in `wall_frame_nltha.py` before you quote it as the code value. Cracking is not in this lab. The study's beams are `0.5 E I` springs, so this lab is stiffer than the fishbone beam.

**Python.** Compute the roof displacement under 100 kN. Check that the two column shears sum to 100 kN.

**Picture.** Free-body diagram before any software.

## Lab 4. One elastic OpenSees member against the hand stiffness

**Status.** Educational software check. It uses the same library as the study and a different model.

**Work.** One cantilever, or one fixed-fixed column, in kN, m, s. Compare `3 E I / H^3` or `12 E I / H^3` with the OpenSees displacement under a known force.

**Pass.** Relative error small enough that a unit mistake would have failed it. A factor of 1000 is a millimetre or a Newton error, not a modelling insight.

**Do not.** Add fibres, a ground motion, or a diaphragm. If OpenSeesPy is not already importable, stop and keep the hand number. Do not install it for this lab.

## Lab 5. Shear building

**Status.** Educational. It prepares the two-degree idea. It is not `_cqc_midspan`.

**Setup.** Two masses, two storeys, shear stiffnesses only. Write `M` and `K`. Find the two circular frequencies from `det(K - omega^2 M) = 0`.

**Hand work.** Equal masses `1`, equal storey stiffnesses `100`. The frequencies are a standard textbook pair. Compute them.

**Python.** `numpy.linalg.eig` on `M^{-1} K`. Sort the positive eigenvalues.

**Link, stated as a link.** The study's two-degree diaphragm model is a wall mass and a mid-span mass, not two storeys. The matrix shape `[[Kw+Kd, -Kd], [-Kd, Kd]]` is the next lab, not this one.

## Lab 6. A four-fibre section

**Status.** Educational section. The study uses a 6 by 6 grid and a 16 by 4 web.

**Work.** Rectangle 450 mm wide, neutral axis at the centre for `N = 0` and symmetric steel. Four steel bars, area of one 20 mm bar, `f_y = 500000` kN/m², `E_s = 200e6` kN/m². Ignore concrete. Find `M_y` from `sum sigma A y` at first yield.

**Then read.** `column_fibers` and `wall_fibers`. Write one paragraph on what the toy left out: concrete, the zero-tension law, the Mander core, the unconfined web, and `n_parallel = 4`.

**Pass.** The toy moment is labelled Educational on the page. The code grid is labelled Source-verified and is not given a fake yield number from this lab.

## Lab 7. One oscillator and a made-up pulse

**Status.** Educational dynamics. The spectrum helper in the repository is the piece that can be reused later. This pulse is not an ESM record.

**Work.** `m = 1`, `k = 4 pi^2`, so `T = 1` s. Damping 5%. Ground acceleration is a single half-sine pulse you define, in m/s². Integrate with central difference or with a few lines you can explain. Record the peak relative displacement.

**Optional source reading.** Read `integrate_sdof` and state that the repository uses a piecewise exact linear-acceleration step, not your central difference.

**Picture.** Displacement against time, and a mark at the peak.

## Lab 8. Read one real record, do not rescale the suite

**Status.** Reads the study metadata. Does not recompute the scale factors.

**Work.** Open `data/ground_motions/records_metadata.csv`. Copy one row: station, PGA, Vs30, 0.25 g factor, 0.35 g factor. Check that the 0.35 g factor is 1.40 times the 0.25 g factor for that row.

**Hand work.** Plateau of `ec8_se` at 5% and `a_g = 0.25` g is 0.75 g. Show `0.25 * 1.2 * 2.5`.

**Stop.** Do not download records. Do not call `acquire_candidates`. The candidate folder is gitignored. On the machine that holds it, the eleven sidecars matched the metadata hashes. A fresh clone does not contain them, and a learner does not need them for this lab. The metadata row is enough. Do not recompute a spectrum and call it a new validation of the suite.

## Lab 9. A short time history, only if you already know the cost

**Status.** Not a reproduction of the 605 runs. A reproduction of the integrator would be one call to `prepare_case` and `run_nltha` on one short input, and only if OpenSeesPy is already present and you have read `run_nltha`.

**Safer version, preferred.** Trace one call on paper. Input: an archetype name, a variant, an acceleration array in g, `dt`. Output keys: `converged`, `convergence_test`, `peak_column_isd`, `peak_diaphragm_drift_m`. State which key is an interstorey drift ratio and which is a length in metres.

**If you do run one case.** Use a record of a few seconds, one archetype, one variant. Write the wall-clock time. Do not loop over 11 records. A failed step is a result. Record the test name. Do not loosen `1e-5`.

## Lab 10. Continuum-to-frame error, from stored numbers

**Status.** Reproduces the arithmetic of the published factors. Does not rerun CalculiX or the matrix.

**Hand work.**

| Comparison | Ratio | What it is |
| --- | --- | --- |
| W-lock building factor | `0.02018/0.00841` | Free S8R deflection over w-locked S8R deflection. Stiffer lock, smaller deflection, factor above 1. Result 2.39952438 |
| Printed −51.75% | `0.00841/0.01743 - 1` | W-lock against the Timoshenko beam, not against free S8R |
| X-strut factor | `0.11915/0.13433` | Free S8R over the X-strut deflection on the 0.50 m panel. Result 0.88699471 |

**Python.** Divide the floats. Compare with `K_WLOCK` and `K_XSTRUT` in `coupling_regime.py`.

**Reading.** Open `results/error_law_fit.json` and copy the four `R^2` values and `n`. Write the sentence: these scores are in-sample, `mu` comes from the same uncracked runs, and there is no free regression coefficient. Do not run `fit()`.

**Picture.** Three bars for the three deflections 0.02018 mm, 0.01743 mm, and 0.00841 mm, with the comparison named under each pair.

## What a learner must not claim after the ten labs

- That a spring plot validates the wall-frame.
- That the four-fibre moment is the column yield in `FACTS.md`.
- That a single short time history updates the 588 count.
- That the CQC `R^2` was tested on a held-out building.
- That CalculiX was rerun because a printed millimetre was divided by another printed millimetre.

## Order and prerequisites

Labs 1 to 3 need statics only. Lab 4 needs a working OpenSeesPy, or it stops. Labs 5 and 7 need a first course in dynamics. Lab 6 needs the fibre sum. Lab 8 needs the metadata file. Lab 9 needs Lab 4's unit discipline. Lab 10 needs the source map and is the first lab that quotes the study's own factors.

## Teaching implementation specification

Commit of the research tree: `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`. This specification tells a teacher how to build the lessons. It is not the lesson text, and it is not a second copy of `wall_frame_nltha.py`.

Two kinds of exercise sit in one pathway.

- **Research reproduction.** The numbers come from a file in the repository. The learner recomputes an arithmetic identity or reads a stored row. The learner does not overwrite a result file.
- **Pedagogical example.** The numbers are chosen so the arithmetic is visible. The example uses the same idea as the research code. It is labelled Educational on the page. It does not change 588 of 605.

The 605-analysis campaign is not a beginner exercise. `fit()` is not a student command, because it overwrites `results/error_law_fit.json`. `write_audit` is not a student command, because it overwrites the audit CSV.

Every module below uses the same fields. Software means OpenSeesPy or CalculiX only where the field says so. If the library is absent, the module stops at the hand calculation and says so.

### Module 1. Two springs and a free body

Research or pedagogical: pedagogical. The same equilibrium idea appears in `static_lateral`.

Starting knowledge: algebra and a force arrow. Prerequisites: none. This is pathway block A and block C, and Lab 1.

Beginner: a stiff spring and a soft spring share a load, and the soft one moves. Undergraduate: springs in series and in parallel, and `sum F = 0` on one storey. Advanced: `alpha = K_d / K_f`, and why a large `K_d` makes a large stiffness error a small drift error.

Equation: `F = k u`, and `u = F / k` for two springs in series. Hand calculation: 100 N/mm and 1 N/mm in series under 100 N. The soft spring takes 100 mm and the stiff spring takes 1 mm. Python: plot displacement against the soft stiffness from 0.1 to 100. Software: none. Picture: two springs and a one-storey free body with a 70/30 shear split of 100 kN.

Expected output: the two displacements and a free-body diagram whose arrows sum to zero. Automated check: the series displacements sum to `F (1/k_1 + 1/k_2)`, and the shear split sums to 100 kN. Assessment: which spring controls the sway when one stiffness is doubled. Viva: B-B1. Misconception: a 50% stiffness error is always a 50% drift error. Completion: the learner can place the project's anchor alphas, about 29 to 67, on the stiff side of this picture, and can say that placement is the anchor frame, not every wall-frame archetype.

### Module 2. Timoshenko beam

Research or pedagogical: the cancellation reproduces `kd_timoshenko`. The vault deflections are a later reading, not this hand calculation.

Starting knowledge: Module 1 and `M = E I kappa`. Prerequisites: pathway D and E. Lab 2.

Beginner: a deep beam sags by bending and by shear. Undergraduate: `5 q L^4 / (384 E I)` plus `q L^2 / (8 k G A)` with `k = 5/6`. Advanced: `phi = 12 E I / (k G A L^2)` in `beam_on_springs`, and why `K_d = q L / d` loses `q`.

Equation: the two terms above. Hand calculation: the educational numbers in mathematical-foundations section 17, at `q` and at `2q`. Python: `timoshenko_midspan` if the learner is in the repository, otherwise the same two terms in NumPy. Software: none. Picture: bending and shear drawn as separate curves.

Expected output: one `K_d` that matches at both load levels. Automated check: relative difference of the two `K_d` values under `1e-12`. Assessment: state the unit of `E I`. Viva: B-U1. Misconception: the educational `K_d` is the vault stiffness. Completion: the learner writes `k = 5/6` with the author-to-confirm mark still attached.

### Module 3. One elastic member, reactions, and a displacement

Research or pedagogical: pedagogical. The unit system and the base-shear check are the research habits. The member is not the wall-frame.

Starting knowledge: Module 2. Prerequisites: pathway H and L. Lab 3 and Lab 4.

Beginner: a cantilever has a hand stiffness `3 E I / H^3` for a fixed base and a free top, lateral load. Undergraduate: nodes, a transformation, and reactions that balance the applied force. Advanced: why a rigid-diaphragm constraint can make a sparse eigensolver fail, which is why `periods` falls back to `-fullGenLapack`.

Equation: `K = 3 E I / H^3`, `V_base = F`. Hand calculation: `E = 33e6` kN/m², a 0.45 m square, `H = 3.3` m, `F = 100` kN. Compute `I`, `K`, and `u = F/K`. Python: the same arithmetic. Software: one OpenSeesPy elastic cantilever in kN, m, s, only if OpenSeesPy is already installed. Compare `u` and the vertical-axis reaction. Do not install a package to finish the lab.

Expected output: hand `u`, and if the library ran, OpenSees `u` and a reaction equal to 100 kN within `1e-8` relative. Automated check: that relative error. If OpenSees is absent, the check is the hand arithmetic only, and the page says the numerical leg was skipped. Assessment: name the unit before reading a force. Viva: B-B2 on rigid and flexible, using this member as the frame spring. Misconception: a picture of the deformed shape is a reaction check. Completion: the learner can point at `static_lateral` and say it is this equilibrium on the fishbone, and that this lab did not run it.

### Module 4. A shear building in time

Research or pedagogical: pedagogical. Rayleigh's two-frequency idea is the research idea. The central difference is not the research integrator.

Starting knowledge: Module 3 and `T = 2 pi sqrt(m/k)`. Prerequisites: pathway F. Lab 5.

Beginner: the mass keeps moving after the push stops. Undergraduate: `m u_ddot + c u_dot + k u = -m a_g`. Advanced: `a_M` and `b_K` matched to 5% at two periods, as in `rayleigh_committed`.

Equation: `T = 2 pi sqrt(m/k)` and `a_M = zeta * 2 * w1 * w3 / (w1 + w3)`, `b_K = zeta * 2 / (w1 + w3)`. Hand calculation: `m = 1`, `k = 4 pi^2`, so `T = 1` s. Then `zeta = 0.05`, `T1 = 1`, `T3 = 0.3`, and the two coefficients. Python: those coefficients. A one-step central difference may be plotted and must be labelled as Educational. Software: none. Picture: a decaying sine, and a sketch of damping ratio against frequency with the two target dots.

Expected output: `T = 1` s and the two Rayleigh coefficients. Automated check: the damping ratio recovered from `a_M / (2 w) + b_K w / 2` equals 0.05 at `w1` and at `w3` within `1e-12`. Assessment: double the mass and state the new period. Viva: B-A3, including the statement that OpenSees receives `(a_M, 0, 0, b_K)`. Misconception: 5% at two elastic periods means 5% after yield. Completion: the learner can say the research call uses the committed-stiffness slot, and that a yielded ratio was not re-measured.

### Module 5. A small nonlinear section

Research or pedagogical: the four-fibre section is pedagogical. The generator grids, the lump, the cover web, and the MinMax library behaviour are research readings. Lab 6.

Starting knowledge: `sigma = E epsilon` and `epsilon = epsilon_a - phi y`. Prerequisites: pathway D and K.

Beginner: the section is many small sticks. Undergraduate: `N = sum sigma A` and `M = sum sigma A y`. Advanced: the research generator, then `_lump_uniaxial`, then the OpenSees tags. Concrete01 has zero tension. The web law is cover on both branches. Mander is used for the column core and the wall boundary. The anchor frame's Concrete02 is a different model.

Equation: the two sums. Hand calculation: two concrete fibres and two steel fibres, areas and lever arms chosen by the teacher and written on the page, `N = 0` by a short search on the axial strain at a stated curvature. Python: the same sums. Do not call `section_equilibrium` and present the toy as the column. Software: optional, one `zeroLengthSection` of the toy fibres if OpenSeesPy is already present. A second optional model imposes a strain past 0.05 on a MinMax material and records the analysis return code. On OpenSees 3.8.0 that return is success and the stress is zero. The research comment says the step fails. The lab reports the return code it actually got.

Expected output: one toy yield moment, labelled Educational, and a one-paragraph description of the research grid: column 6 by 6 with a 75 mm cell against a 40 mm cover, web 16 by 4 all cover, boundaries 4 by 4, bars added without removing concrete area, then lumped to `z = 0`. Automated check: the toy `N` is under `1e-6` of the axial scale used, and the moment matches a second implementation of the same sums. Assessment: why `N = 0` still needs a search. Viva: B-U3 and B-A2. Misconception: the web `if` confines the web, or a four-fibre moment is the `FACTS.md` yield. Completion: the learner can separate the generator, the lumped section, and the toy.

### Module 6. One oscillator and one real header

Research or pedagogical: the oscillator on a sine pulse is pedagogical. `harmonic_benchmark` is the research cousin of that pulse. Reading one metadata row reproduces a research record identity and does not rescale the suite. Labs 7 and 8.

Starting knowledge: Module 4. Prerequisites: pathway G.

Beginner: a made-up pulse is a function the teacher wrote. A real record is a measured history with a station, an instrument, a sampling interval, and a licence. Undergraduate: pseudo-acceleration of one oscillator, and the code plateau `ag * 1.2 * 2.5` at 5% for Type 1 soil B as coded. Advanced: individual log-MSE scale, then one suite factor at least 1. The 0.35 g factor is 1.40 times the 0.25 g factor. The stored spectrum file says the suite passed. This lab does not recompute it.

Equation: plateau `0.25 * 1.2 * 2.5 = 0.75` g. Hand calculation: that product, and `1.40 * SF` for one metadata row. Python: `ec8_se` at three periods only after the plateau is done by hand. Software: none. Picture: a sine pulse drawn as a formula, beside a metadata row drawn as a table. Do not draw a recomputed record spectrum unless the learner has actually integrated one, and then label it as the learner's spectrum.

Expected output: 0.75 g, one station row, and the 1.40 check. Automated check: the factor ratio minus 1.40 is under `1e-9` relative, allowing the CSV's printed decimals. Assessment: say what a scale factor multiplies. Viva: B-U4. Misconception: the sine pulse is one of the eleven ESM records, or a stored `passed` flag is a spectrum the learner has just computed. Completion: the learner can name ESM 3.0, `dt = 0.005` s, units that were cm/s² in the sidecar and g in the stored series, and the absence of the original ASC text from git.

### Module 7. The integrator, on paper

Research or pedagogical: this module reproduces the research control flow. It does not reproduce the 605 responses. Lab 9.

Starting knowledge: Modules 4 and 5. Prerequisites: pathway M.

Beginner: the ground acceleration is applied in steps, and the peak drift is what the study keeps. Undergraduate: gravity first, then the transient. Advanced: HHT 0.9 with the v3.8.0 `gamma` and `beta`, Newton line search with `-tol` 0.8 meaning the line-search ratio, `NormDispIncr` 1e-6 then 1e-5, batches of 10 steps of 0.02 s, cut to `dt/256`, grow by 1.25, process kill at 180 s.

Equation: none beyond `n = 1 / 0.02 = 50` steps in one second. Hand calculation: that count, and the halved steps `0.02, 0.01, ..., 0.02/256`. Python: none that integrates the building. Software: read `run_nltha` and `_one_step`. An optional single short call is allowed only if OpenSeesPy is already present, on one archetype, one variant, and a few seconds of one record. Record the wall-clock time and the test name. Do not loop. A failed step is a result. Do not loosen `1e-5`.

Expected output: a one-page trace with the keys `converged`, `convergence_test`, `peak_column_isd`, and `peak_diaphragm_drift_m`, and a sentence that says which is a drift ratio and which is a length in metres. Automated check: the trace names the functions and the tolerances. It does not assert a new converged count. Assessment: a small residual on a partial record is an unfinished analysis. Viva: B-A3 and B-B3. Misconception: a timeout is an OpenSees divergence message. It is a process kill, and the unbalance cell is empty. Completion: the learner can list the 17 unfinished keys from the source map and can leave them inside 605.

### Module 8. Stored continuum-to-frame factors

Research or pedagogical: research arithmetic on stored prints. CalculiX is not rerun. Lab 10, pathway J and N.

Starting knowledge: Module 2. Prerequisites: the source map.

Beginner: a shell mesh, a beam formula, and a truss can disagree, and the frame may or may not care. Undergraduate: percent error `(model - reference) / |reference|`. Advanced: the building multiplies `K_d` by the stored factors. It does not remesh the vault inside the time history.

Equation: `0.02018/0.00841`, `0.00841/0.01743 - 1`, and `0.11915/0.13433`. Hand calculation: those three. Python: the same divisions, compared with `K_WLOCK` and `K_XSTRUT`. Software: read `FACTORS` and the audit role. Do not call `write_audit`. Picture: three bars for 0.02018 mm, 0.01743 mm, and 0.00841 mm, each pair named.

Expected output: 2.39952438, about −51.75%, and 0.88699471, each with its reference deflection. Automated check: the two factors match the constants in `coupling_regime.py` to the printed digits. Assessment: say which comparison each percentage belongs to. Viva: B-A1. Misconception: −51.75% is the nonlinear drift error, or 1.1274 is the current X-strut factor. Completion: the learner can also say that nine of eleven rung-4 rows are outside 5% in the README statement, and that this lab did not reopen the mesh files.

### Module 9. The in-sample error law, and the journal

Research or pedagogical: research reading. Pathway O, P, Q, and R.

Starting knowledge: Modules 7 and 8, and `R^2 = 1 - SS_res/SS_tot`. Prerequisites: pathway B.

Beginner: two modes can peak together or apart. Undergraduate: SRSS adds squares. CQC multiplies by `rho_ij`. Advanced: four closed forms, no free coefficient, selected by the higher one-to-one `R^2` on 44 medians of centre-line drift-ratio percent error. The predictor is a two-mass spectral-displacement percent error. `mu` comes from the same uncracked runs.

Equation: Der Kiureghian `rho` at equal frequencies equals 1. Hand calculation: that identity at `zeta = 0.05`. Python: `_rho_cqc` on `wi = wj` if imported without calling `fit()`. Otherwise the algebra on paper. Software: open `results/error_law_fit.json` and copy the four scores and `n = 44`. Do not run `fit()`.

Expected output: the four `R^2` values, the chosen name `two_dof_ductility`, and the sentence that the score is in-sample. Automated check: the copied `R^2` matches the JSON field exactly, and the script that does the copy does not write the JSON. Assessment: explain a negative `R^2`. Viva: B-A4, B-A5, B-R1, B-R2, B-R3. Misconception: the fit was validated, the observation is the diaphragm offset in metres, or 577 is the current count. Completion: the learner can state 588 of 605 from the journal, can name the three archetypes omitted at 0.35 g, and can separate a reproduction note from a new study.

### What the teacher checks before calling the pathway finished

The learner's page distinguishes every Educational number from every repository number. The page cites commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911` when it quotes the journal. It does not say the solvers were rerun unless the learner actually ran the optional one-member or one-record exercise, and then it names that exercise. It keeps the author-to-confirm marks on `k`, on expression (A.9), on the hoop strain 0.10, on the 0.5 wall-shear factor, on 30 MPa used as both characteristic and mean, and on the spectrum clause.

## Teaching readiness and remaining evidence gaps

The ten labs and the nine modules above are ready to teach as Academy exercises with the caveats in `B-diaphragm-rom-seismic.md`.

They are not a frozen reproduction of the 605 analyses. Mesh files, the original ASC text, the historical OpenSees pin, a yielded damping check, and a held-out CQC score remain open. A teacher who assigns Module 7's optional OpenSees call is assigning a new short run. That run does not update the dossier, and the learner's write-up says so.
