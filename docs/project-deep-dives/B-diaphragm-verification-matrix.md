# Project B verification and validation matrix

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

Evidence: `C:\Users\ASUS\diaphragm-rom-seismic` at `32c8121`. Solvers were not rerun for this matrix. A check that exists only as a proposal is marked Educational.

Numerical verification asks whether the arithmetic, the discrete model, and the solver did what the equations say. Experimental validation asks whether the model matches a physical test. This repository has verification evidence. It does not contain a laboratory diaphragm test. Agreement between an S8R mesh and a hand formula is verification of one model against another.

## Matrix

| Check | Kind | Evidence on file | What it does not show | Still to do |
| --- | --- | --- | --- | --- |
| `K_d` independent of `q` | Verification, analytical | `kd_timoshenko` evaluates the deflection at `q = 1`. The formula is linear in `q`, so `q` cancels | That the shell is linear, or that `k = 5/6` is right for a vault | Learner test at `q` and `2q`. Do not retune `k` |
| Timoshenko beam versus flat-plate S8R | Verification, model to model | Rung-2 path in `deep_beam` and `timoshenko_midspan`. Printed-record checks read the stored comparison | A cracked or yielding diaphragm | Mesh study was not reopened |
| Membrane patch test | Verification, numerical | `membrane_stiffness`: three affine boundary strains, reactions over area | In-plane stiffness of a vault with free vertical displacement. That is `shell_membrane_stiffness` | Interior stress recovery was not re-derived |
| Vault versus w-lock | Verification, model form | Recorded prints: free S8R 0.02018 mm, Timoshenko 0.01743 mm, w-locked S8R 0.00841 mm on the 0.60 m shell. Building factor `0.02018/0.00841 = 2.39952438`. Printed −51.75% is w-lock against Timoshenko | A nonlinear time-history error | Audit CSV was not re-opened in the documentation pass. If a print disagrees with that CSV, the CSV wins |
| X-strut panel | Verification, model form | Calibration in `calibrate_panel` matches `Et` and `Gt` by virtual work. Building factor `0.11915/0.13433 = 0.88699471` on the 0.50 m panel, so the grid is softer. Nine of eleven rung-4 rows are outside 5% in the README statement | That matching a cell stiffness matches a yielding building | Deflections were taken from the recorded prints, not a new CalculiX run |
| Storey equilibrium | Verification, analytical | `static_lateral` applies a roof force and requires the base shear to match. Anchor elastic base-shear relative error 2.457e-9 is a README and check-script claim. This pass did not run the check | Dynamic equilibrium at every time step | Run `check_nltha_engine.py` only when a short OpenSees check is intended. It is not the 605-run matrix |
| Section yield | Verification, section | `section_equilibrium` and an OpenSees `zeroLengthSection` check. README yield-moment relative error 1.043e-4. Not rerun here | Confinement of the wall web. The web law is cover | Author must confirm `fck` used as `fcm` |
| Mander core | Verification of a formula, not a test | `mander` in `rc_frame_nonlinear.py`: rectangular hoop, `ke`, `fl`, `fcc/fc = -1.254 + 2.254 sqrt(1+7.94 fl/fc) - 2 fl/fc` | A confined wall web. The web `if` sets the law back to `cover` | Hoop ultimate-strain factor 0.10 is marked author-to-confirm |
| Gravity balance | Verification | Anchor: 20 steps of `LoadControl` 0.05, vertical reaction within 1e-6, then `loadConst`. Wall-frame: 10 steps, `NormUnbalance` 1e-6 | That gravity moments are the right design moments | Wall-frame gravity residual was not extracted from a new run |
| Modal fallback | Verification, solver | `periods` tries Arpack, then `-fullGenLapack` if the rigid master fails | That T1 is the in-plane mode a designer expects | Mode-shape plots were not opened |
| Rayleigh targets | Verification of the coefficients | `rayleigh_committed` sets 5% at T1 and T3 on mass and committed stiffness | That 5% remains 5% after yield. The stiffness coefficient stays on the initial committed tangent | A yielded-cycle damping check is new work |
| Time integrator | Verification, implementation | HHT with argument 0.9. OpenSees v3.8.0 one-argument constructor sets `gamma = 0.6` and `beta = 0.3025`. Equilibrium during iteration is at `t + 0.9 dt` | Period elongation on the wall-frame. The historical build that wrote the journal is unpinned | Do not invent an amplification factor. The v3.8.0 constructor is the library now installed |
| Convergence protocol | Verification, solver | Batch `NormDispIncr` 1e-6 for 25 iterations, then `_one_step` at 1e-6 and 1e-5. Never looser. Substep to `dt/256`. Process cap 180 s is a kill, not an OpenSees test name | That a converged step is a credible hinge rotation. `MinMax` in OpenSees v3.8.0 does not fail the step. It returns success and zeroes the stress | The 17 unfinished rows stay in the count |
| Journal identity | Verification, bookkeeping | 7×11×5 = 385 at 0.25 g. Four archetypes ×11×5 = 220 at 0.35 g. Total 605. Read-only recount 588 converged | Physical credibility of the 588 | See the source map for the 17 rows |
| Time-step sensitivity | Verification, reported | A methods-log statement of about 1% on wall drift and wall steel, and about 7% column drift and 13% column steel, for 0.02 s against 0.01 s on a 20 s slice | A new sensitivity run. This pass did not repeat it | Mark the sentence as a stored log, not a fresh result |
| Ground-motion suite | Verification of a selection rule and of file identity | Metadata CSV. On this disk, all 11 `sha256_asc` values match one sidecar and the raw bytes match `sha256_raw_file`. Stored series start at 0. Scale ratios agree with the metadata to about 1e-7. MCE/DBE is 1.40. `gm_spectrum_check.json` stores `passed` true | A spectrum recomputed in this pass. Original ASC text is not in git. The clause 3.2.3.1.2 citation is author-to-confirm | Do not say this pass validated spectral matching |
| Coupling plateau | Verification, numerical sensitivity | `coupling_threshold.json`: anchors 66.558, 57.722, 28.861. Half-spring shifts under 0.03%. `alpha_crit` 0.04429227676355003. `alpha_crit_from_rows` was read through the falling and rising crossings | The fishbone wall-frame. The sweep uses the three-frame anchor | The JSON remains the stored number. This pass did not rerun the sweep |
| Error-law score | In-sample numerical comparison | Four closed forms, `n = 44`, no free coefficient. Best `R^2` 0.71535230005656 | Predictive validation. `mu` comes from the same uncracked runs. The predictor is a 2DOF spectral displacement. The observation is a centre-line drift-ratio percent error | A held-out record or a held-out archetype would be new work |
| Printed-record suite | Verification, file integrity | `check_suite.py` checks printed records and 87 relative Markdown links. It does not call CalculiX or OpenSees | Solver correctness | Not executed in this pass |
| Mesh convergence | Outstanding | README discusses mesh ratios. This pass did not open the mesh files | A mesh claim beyond that sentence | Open the mesh record before teaching a mesh number |
| Laboratory diaphragm | Experimental validation | None in the repository | Anything about a physical floor | Do not call the S8R comparison a test of a building |
| Code clauses | Not verified text | The source names EN 1998-3 (A.9), EN 1998-1 spectrum and scaling language, and a 10% diaphragm note in `displacement_excess`, each with an author-to-confirm mark | A licensed-PDF confirmation | The author confirms the clause. The dossier does not |

## Success of the solver and credibility of the response

A row with `converged` true reached the end of the record inside the test rules. That is a numerical fact.

It is not, by itself, a physically credible structural response. The following limits stay inside a converged row:

- Cover concrete has zero tension. `FCTM` and `ETS` exist in the file and `Concrete01` does not use them.
- The source comment intends `MinMax` at ±0.05 to fail a trial. OpenSees v3.8.0 commits a failed state as zero stress with a tiny tangent instead. Recorded strains just inside 0.05 show that the fence was approached. They do not prove that the Newton step was rejected. A committed failure would leave the wrapped strain at the last in-limit commit, because a failed commit does not update the wrapped material.
- Wall web fibres are unconfined, including inside the cover line.
- Fibre hinges sit at column ends and at the wall base only. Upper wall storeys are elastic.
- Beams are rotational springs at `0.5 E I`, not fibre beams.
- Wall shear area uses `0.5 * (5/6) * tw * lw`. The 0.5 and the 5/6 are marked for the author.
- Rayleigh damping is 5% on the elastic periods.
- The fishbone puts several column lines into one fibre section.
- Diaphragm flexibility enters as a multiplier on an elastic Timoshenko beam, not as a new shell.

A row with `converged` false is an unfinished integration. It must stay in the 605. Dropping it would change the median. The error law already drops a pair when the reference run failed. That rule is in the percent-error writer. It is a missing-data rule, not a proof that the failed run would have matched.

## Uncertainty, as far as the files go

| Source | What is quantified | What is not |
| --- | --- | --- |
| Record-to-record | Medians over the records that both converged. Wilcoxon paired tests and 10000 bootstrap medians, seed 11, are written by `run_nltha_matrix._write_errors` | A different suite |
| Model form | Five diaphragm factors on the same frame | A solid model of the slab, or torsion of a real plan |
| Statistical model of the error | In-sample `R^2` and RMSE of closed forms | Out-of-sample error |
| Discretisation | Hinge length and fibre grids are fixed in code | A fibre-count study |
| Parameter | `k`, hoop strain 0.10, shear factor 0.5, `fck` as `fcm`, cracked factor 0.5 | A calibrated posterior |

## Documents that still print an obsolete count

Do not rewrite them. Teach the current file and say what the old sentence was.

| Document | Obsolete content | Authoritative replacement |
| --- | --- | --- |
| `LOG.md` | 577 of 605, and the first-pass 500 | `results/nltha_matrix_journal.csv` at `32c8121`, 588 of 605 |
| `docs/handoff.md` | An older paragraph with 577. One paragraph said the manuscript had not yet been edited. A later paragraph records the sync | Current `paper/main.tex` and `FACTS.md`, both 588 |
| `docs/decisions.md` | 444 of 605, and the old multipliers 1.1274 and 0.4825 | Current `FACTORS` and `K_XSTRUT`, `K_WLOCK` |
| Site CV at `751256d` | 577 and 95.37% | Site CV at `849b4fa`, 588 and 97.19% |
| Gitignored archive journal | 444 converged | Not in a fresh clone. Do not cite it as the public result |

Current README lead, current manuscript, current facts lock, and current site CV should not be listed as needing a count correction. README sentences that the printed-record lock still requires, including the locked bay text that Part C is not started, are a second layer. Teaching uses the current layout section and the matrix paragraph.

## Teaching readiness and remaining evidence gaps

Commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`. The label table is in `B-diaphragm-rom-seismic.md`. This matrix is the verification half of that judgement.

Checks above the laboratory row are source or stored-file checks. The word Educational on a proposed learner test means the test is not a result of this repository. No row in this file was produced by rerunning CalculiX, OpenSees, `fit()`, or the 605 analyses during the readiness pass.

The project can be taught as a verification dossier. It cannot be taught as an experimentally validated diaphragm. The missing physical test is a property of the repository, and the lesson should say so in those words. The MinMax row is a documentation correction against OpenSees v3.8.0, not a patch to the research source. The research comment stays where it is. The Academy sentence follows the library source.
