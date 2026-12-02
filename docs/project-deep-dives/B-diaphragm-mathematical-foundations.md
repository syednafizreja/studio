# Project B mathematical foundations

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.
The Studio application remains MIT.

Checkout: `C:\Users\ASUS\diaphragm-rom-seismic` at `32c8121`.

Two lanes are kept apart.

- **Implemented.** The equation is in a named function. The derivation below is the algebra that function evaluates. A step that the source does not write out, such as an HHT update inside OpenSees, is named as library behaviour.
- **Educational.** A derivation for teaching. The repository does not execute it. A learner must not report an educational number as a project result.

Symbols are defined at first use. Units are the units of the file that holds the equation.

## 1. What the building is, before the equations

**First-year picture.** A wall-frame building has stiff concrete walls and more flexible frames of columns and beams. In an earthquake the ground accelerates sideways. Inertia tries to leave the floors where they were. The floors are the pieces that drag the frames and the walls along together.

A floor diaphragm is that horizontal system. If the floor is very stiff in its own plane, the walls and frames at one level move almost as one rigid shape. If the floor is long, thin, or cracked, the middle can drift farther than the ends. The walls then do not pick up the share of load a rigid-floor model would give them.

A wrong stiffness can be too large or too small. Too large pulls the middle back toward the walls and can hide a local drift. Too small lets the middle run ahead and can overload the frames between the walls. Whether that error matters depends on how stiff the floor already is compared with the vertical system. A floor that is already many times stiffer than the frames can be halved and the sway barely changes. A floor whose stiffness is comparable to the frames will show the change.

**Undergraduate.** Equilibrium of a storey still holds. The sum of wall shears and frame shears equals the storey inertia. Kinematics change with the diaphragm model: one shared displacement, or a displacement field along the span.

**Research.** This repository compares a linear continuum shell with beam and truss substitutes, then applies the stiffness ratio, not the shell mesh, inside a nonlinear wall-frame time history. The research claim is about when that ratio moves a drift, not about a new constitutive law for concrete.

## 2. Storey equilibrium

**Implemented, as a static check.** `static_lateral` in `wall_frame_nltha.py` splits a roof force equally across frame lines and requires the recovered base shear to match the applied force.

Educational free body, which is the same balance the check is protecting:

`V_walls + V_frames = V_storey`

| Symbol | Meaning | Unit in the wall-frame file |
| --- | --- | --- |
| `V_walls` | Sum of wall base shears | kN |
| `V_frames` | Sum of column base shears | kN |
| `V_storey` | Applied lateral force, or the inertial storey force in a dynamic step | kN |

Assumption: a planar cut. The fishbone has already collapsed the width. Out-of-plane shear is not in this balance. The dynamic case replaces `V_storey` with mass times absolute acceleration. The repository records base reactions from OpenSees. It does not print this equation.

## 3. Timoshenko mid-span deflection

**Implemented.** `timoshenko_midspan` and `kd_timoshenko` in `partA_mechanics/reduced.py`.

```
d = 5 q L^4 / (384 E_t D^3 / 12) + q L^2 / (8 k G_t D)
K_d = q L / d
```

The code evaluates `d` at `q = 1` and returns `L / d`, which is the same `K_d`.

| Symbol | Meaning | Unit in the docstring |
| --- | --- | --- |
| `L` | Span | m |
| `D` | Depth of the diaphragm beam | m |
| `E_t` | Extensional rigidity from the shell cell | N/m |
| `G_t` | Shear rigidity from the shell cell | N/m |
| `q` | Uniform in-plane line load | N/m |
| `k` | Shear coefficient, `K_SHEAR = 5/6` | dimensionless |
| `d` | Mid-span deflection | m |
| `K_d` | Secant stiffness `q L / d` | N/m |

**Derivation of the cancellation.** Both terms of `d` are proportional to `q`. Write `d = q * d_1` where `d_1` is the deflection at `q = 1`. Then `K_d = q L / (q d_1) = L / d_1`. Doubling `q` doubles `d` and leaves `K_d` unchanged. That is linearity of this beam, not a property of a cracked shell.

**Assumptions.** Simply supported deep beam. Bending inertia `I = D^3/12` per unit of the rigidity definition the file uses, because `E_t` already includes the thickness. Shear area enters as `k G_t D`. Superposition of bending and shear. No geometric stiffness. The source says the author must confirm `k = 5/6` for a shell diaphragm. Do not treat 5/6 as a verified shell coefficient.

The continuum supports are different. `deep_beam` holds `v = 0` on both end depths and `u = 0` at the left mid-depth. The closed formula is the textbook beam with the same intent. The comparison is allowed to disagree.

## 4. Timoshenko element on springs

**Implemented.** `beam_on_springs`.

`EI = E_t D^3 / 12`, `kGA = k G_t D`, `phi = 12 EI / (kGA L_e^2)`.

The 4 by 4 matrix uses `c = EI / (L_e^3 (1+phi))` and the standard entries:

|  | `v_i` | `theta_i` | `v_j` | `theta_j` |
| --- | --- | --- | --- | --- |
| `v_i` | `12 c` | `6 c L_e` | `-12 c` | `6 c L_e` |
| `theta_i` |  | `c (4+phi) L_e^2` | `-6 c L_e` | `c (2-phi) L_e^2` |
| `v_j` |  |  | `12 c` | `-6 c L_e` |
| `theta_j` |  |  |  | `c (4+phi) L_e^2` |

The matrix in the file is symmetric. Frame springs `K_f` are added to the transverse diagonal at each frame line. The rigid displacement is `u_rigid = (q * sum of spans) / (sum of K_f)`.

`phi` is the shear flexibility. `phi = 0` recovers the Euler-Bernoulli matrix. The repository does not set `phi` to zero for the diaphragm beam. Euler-Bernoulli is the educational limit, not a second implemented diaphragm.

`displacement_excess` returns the largest `(u - u_rigid) / |u_rigid|`. The docstring names EN 1998-1 4.3.1(4) and a 10% note, and says the author must confirm the sentence against the PDF. The function itself returns the ratio. It does not enforce 10%.

## 5. Membrane stiffness of a cell

**Implemented.** `membrane_stiffness` and `shell_membrane_stiffness`.

Three affine boundary displacements, strain magnitude `1e-4`:

`u = eps_xx x + 0.5 gamma_xy y`

`v = eps_yy y + 0.5 gamma_xy x`

Resultants from the work of the boundary reactions:

`S_xx = sum(R_x x) / (L_x L_y)`

`S_yy = sum(R_y y) / (L_x L_y)`

`S_xy = sum(R_x y + R_y x) / (2 L_x L_y)`

Column `k` of `A` is `S / e_k`. `A` is 3 by 3, Voigt order `xx, yy, xy`, units N/m because a resultant divided by a strain is a force per length.

**Assumptions.** Linear static CalculiX. Boundary nodes prescribed. For the vault, boundary `z = 0` and interior nodes free, including vertically. No geometric stiffness. The vault surface is

`z = rise * sin(pi x / L_x) * sin(pi y / L_y)`

in `sinusoid_bay`. The deck writer emits `*ELEMENT, TYPE=S8R`.

The recorded smooth-cell rigidities used downstream are `SHELL_ET = 0.40763` and `SHELL_GT = 0.46892` times the plate modulus and thickness, then scaled by the S8R-to-Timoshenko deflection ratio inside `cell_rigidities`. Those factors, `E_FLOOR = 33e9` Pa, `NU = 0.2`, and `T_PLATE = 0.06` m, live in `diaphragm_audit.py` and are imported by the wall-frame. `33e9` Pa is 33 GPa. The wall-frame's own `EC = 33.0e6` kN/m² is the same modulus in OpenSees units. The audit comment says the prints state `E = 3.3e10` Pa, which is this value.

## 6. X-strut calibration

**Implemented.** `calibrate_panel`.

Linear shear does not stretch the chords. The code checks that a unit chord with a trace diagonal returns a shear resultant small beside the unit-diagonal shear, and raises if it does not. Then

`EA_diag = G_t / G_t(EA_diag=1)`

`EA_chord = (E_t - EA_diag * E_t(EA_diag=1)) / E_t(EA_chord=1)`

Modulus in the truss deck is 1, so area stands for `EA`. Units N, because `E_t` is N/m and the unit-panel resultants are N/m.

The building does not rerun this calibration inside each time history. It multiplies `K_d` by the stored factor `K_XSTRUT = 0.88699471`, which is `0.11915/0.13433` from the 0.50 m panel deflections. The extra deflection of the truss is the +12.74% print. A factor of 1.1274 would be the reciprocal mistake. It is not the current source.

## 7. Coupling ratio

**Implemented as a sweep on the anchor frame, and as a modal ratio on the wall-frame.**

`alpha = K_d / K_f`

In `coupling_regime.py` a perturbation multiplies `K_d` by `(1+factor)`. The half-spring case is factor `-0.50`. `alpha_crit` is a log interpolation of the alpha where the half-spring shift crosses 5%:

`log a = log a_0 + ((5 - s_0)/(s_1 - s_0)) * (log a_1 - log a_0)`

`a = exp(log a)`

in `_cross`. Stored results, not recomputed: anchors 66.558, 57.722, 28.861. Half-spring shifts 0.01329228%, 0.015275881%, 0.02977328%. `alpha_crit = 0.04429227676355003`. `alpha_floor = 0.0007450520540906048`. Peak half-spring shift 12.878585% at alpha 0.01.

Wall-frame modal alphas in `results/archetype_modal.csv` are a different building. Examples read from that file: `bare_3s` 267.419, `dual_L2_3s` 0.258857, `dual_L4_3s` 0.04316. The anchor plateau and the wall-frame alpha are not interchangeable.

## 8. Fibre equilibrium, educational model first

**Educational. Not the repository grid.**

Two fibres on a section with no axial load. Fibre 1 at `y = +h/2`, area `A`, steel. Fibre 2 at `y = -h/2`, area `A`, steel. Concrete is omitted so the arithmetic stays visible.

Plane sections remain plane:

`epsilon(y) = epsilon_a - phi * y`

Sign: positive `phi` compresses positive `y` if the minus is kept as in `section_equilibrium`. The repository uses `eps = eps_a - phi * y`.

`N = sum sigma_i A_i`

`M = sum sigma_i A_i y_i`

For `N = 0` and an odd steel pair, `epsilon_a = 0` and `M = 2 * (E_s phi h/2) * A * (h/2)` while both bars are elastic. Yield when `E_s phi h/2 = f_y`, so `phi_y = 2 f_y / (E_s h)` and `M_y = f_y A h`.

Units if `f_y` is kN/m², `A` is m², and `h` is m: `M_y` is kN·m.

This toy has no concrete, no confinement, and no cover. It teaches only `N` and `M`.

## 9. Fibre model as implemented

**Implemented.** `section_equilibrium` in `wall_frame_nltha.py` is the same sum, over the real fibres, with a uniaxial law `_stress`.

Cover `Concrete01`, compression negative:

| Parameter | Value | Unit |
| --- | --- | --- |
| `fpc` | −30000 | kN/m² |
| `epsc0` | −0.002 | strain |
| `fpcu` | −6000 | kN/m² |
| `epsU` | −0.005 | strain |

Zero tension. The envelope falls to 0.20 of the peak stress.

Core: `mander` returns `fcc = fc * ratio` with

`x = f_l / f_c`

`ratio = max(1, -1.254 + 2.254 sqrt(1 + 7.94 x) - 2 x)`

`f_l = k_e * 0.5 * (rho_x + rho_y) * f_yh`

`k_e` is the product of the in-plane arching term and the hoop-spacing term, divided by `1 - rho_cc`, and clipped to [0, 1]. The docstring says the author must confirm the rectangular mean-pressure reduction.

Then `_concrete_law` sets the peak strain to `epsc0 * (1 + 5 (fcc/fc - 1))` and

`eps_cu = 0.004 + 1.4 rho_s (f_yh / fcc) * HOOP_EPS_SM`

with `HOOP_EPS_SM = 0.10`. Residual stress `0.20 fcc`. The 0.10 factor is marked for the author.

Steel `Steel02`: `fy = 500e3` kN/m², `E = 200e6` kN/m², `b = 0.01`, `R0 = 18`, `cR1 = 0.925`, `cR2 = 0.15`. The kinematic rules are OpenSees. The repository does not recode Menegotto-Pinto.

A parallel elastic material of `1e-4 E_c` keeps a nonzero tangent. `MinMax` wraps the parallel concrete and the steel at strain ±0.05 (`wall_frame_nltha.py`, `_define_materials`). The comment on that call says a trial past 5% strain fails the step. OpenSees tag v3.8.0, file `SRC/material/uniaxial/MinMaxMaterial.cpp`, does something else. `setTrialStrain` returns 0 when the trial strain is outside the limits, sets the failed flag, `getStress` returns 0, and `getTangent` returns `1.0e-8` times the initial tangent. `commitState` stores the failed flag and does not commit the wrapped material. A later trial that returns inside the limits clears the trial flag before commit. After a failed state is committed, later trials stay at zero stress. The public OpenSeesPy description says the stress and the tangent become 0. The C++ tangent is the small residual above, not a hard zero. The installed interpreter on 2026-12-02 reports OpenSeesPy 3.8.0.0. `environment.yml` does not pin that package. The November journal does not name its build. Teach the v3.8.0 source for the library that is installed now. Do not teach the repository comment as the solver's behaviour.

**Discretisation.**

- Column: 6 by 6 concrete grid on 450 mm square, 8 bars of 20 mm. `n_parallel = 4` lumps the column lines of the fishbone into one section.
- Wall web: 16 by 4. The confinement test is written and then sets the law to `cover` on both branches. Web concrete is unconfined.
- Wall boundaries: 600 mm at each end, 4 by 4 concrete cells, `wallcore` only when the cell is inside the cover. 12 bars of 20 mm.
- Integration: Gauss-Legendre, 3 points on the hinge length `L_p`, 2 points on the elastic clear span. The clear span uses the origin tangent of the fibre section, not a second nonlinear law.
- Wall fibre hinge only at the base. Upper wall storeys are elastic because an upper fibre hinge lost its tangent. That sentence is the source comment at `_mesh_storey`, not a new diagnosis. Columns use hinge slots `{0, 3}`.
- Before the fibres reach OpenSees, `_lump_uniaxial` adds areas that share a rounded `y` and a material, then places the sum at `z = 0`. The docstring says axial force and in-plane moment stay the same, because the joints fix rotation about global Y. The drawn 6 by 6 grid is the generator. The section OpenSees receives is one fibre per lever arm and material.

A read-only count of the generator, before that lump, gives the column grid 16 core fibres and 20 cover fibres. The cell size is 75 mm. The outer centres sit at ±0.1875 m. The cover test is `h/2 - COVER = 0.185` m, so the tagged cover band is one 75 mm cell while `COVER` is 40 mm. On the wall web, all 64 fibres are `cover`. The inner branch at `wall_fibers` assigns `cover` as well. If that branch assigned `wallcore`, the split would be 32 and 32. It does not. Each 600 mm boundary is a 4 by 4 grid. The length-direction cover test uses the cell centre. Those centres fall inside `lw/2 - COVER`, so the 40 mm end cover is tagged `wallcore`. The outer thickness centres at ±0.1125 m fail `tw/2 - COVER = 0.11` m and stay `cover`. Bar areas are appended. Concrete area is not reduced by the bars. `n_parallel = WIDTH_BAYS + 1 = 4` copies the column grid before the lump. `WALLS_PER_END = 2` copies the wall grid into one section. The module docstring states that doubling.

`mander` takes hoop diameter from `HOOP_D = 0.010` m in `rc_frame_nonlinear.py`. The wall-frame call passes its own `FYH = 500e3` kN/m², `FCM = 30e3` kN/m², `HOOP_S = 0.10` m, and `HOOP_LEGS = 4`. The wall file does not define a hoop diameter. Evaluating the copied formulas on those constants, in a read-only pass that did not call OpenSees, gives column `ke = 0.31710869790876745`, `fl/fc = 0.04487506106935175`, `fcc/fc = 1.2812726240798353`, and wall-boundary `ke = 0.5665779492782005`, `fl/fc = 0.09594757219714381`, `fcc/fc = 1.5459226333333989`. Those ratios are not journal outputs. The arching term uses one gap, `bc - bar diameter`. `n_long` enters `rho_cc` only. The column has 8 bars, so intermediate-bar arching is outside this formula. The `mander` docstring already tells the author to confirm the rectangular reduction.

The beam spring is separate. `inertia_beam = 0.5 * BEAM_B * BEAM_H**3 / 12` with `BEAM_B = 0.30` m and `BEAM_H = 0.50` m. `k_rot = 12 * n_beams * EC * inertia_beam / BAY` with `n_beams = WIDTH_BAYS = 3`, material tag 20, on a `zeroLength` rotation. The comment marks the 0.5. The factor 12 is the far-end-fixed stiffness `12 EI/L`. A spring that represents equal end rotation of a beam would use `6 EI/L`. The source does not say which idealisation was intended beyond the cracked-inertia comment. The column section represents 4 lines. The spring multiplies 3 bays.

Hand yield searches `epsilon_a` so that `N = 0` at a trial curvature, using zero-tension concrete. `Cover` tension constants in the file are unused by `Concrete01`. The anchor frame in `rc_frame_nonlinear.py` uses `Concrete02`, with tension, on a different geometry. That file's pushover is not a row of the 605.

`fck` is used as 30 MPa where a mean strength would usually be `fck + 8`. The source treats 30 MPa as the curve it states. The author confirms whether that is intended. This note does not change the number.

## 10. Plastic hinge length

**Implemented.** `plastic_hinge_length`.

`L_pl = L_v/30 + 0.2 h + 0.11 d_bL f_y / sqrt(f_c)`

`f_y` and `f_c` in MPa. `d_bL` in metres. Result in metres.

Column `L_v = 0.5 * 3.3` m. Wall base `L_v = (2/3)` of the building height. Section depth `h` is the column depth or the wall length `l_w`, as the function is called. Stored values quoted from the inspection: column `L_p` 0.3458316 m. Wall code length 1.6208316 m on three storeys and 1.8408316 m on six. The base hinge is then capped so a clear span remains. The clause label EN 1998-3:2005 (A.9) is the author's citation and is not confirmed against the PDF in this dossier.

## 11. Equation of motion and damping

**Implemented as an OpenSees assembly, not as a hand-written residual.**

Educational single-degree form, which is what `integrate_sdof` solves for a spectrum:

`u_ddot + 2 zeta omega u_dot + omega^2 u = -a(t)`

| Symbol | Meaning | Unit |
| --- | --- | --- |
| `u` | Relative displacement | m |
| `omega` | `2 pi / T` | rad/s |
| `zeta` | Damping ratio, 0.05 in the spectrum | dimensionless |
| `a(t)` | Ground acceleration | m/s² inside the integrator. Files store g |

`integrate_sdof` uses the Nigam–Jennings piecewise exact step for ground acceleration linear between samples. `response_spectrum` integrates an accelerogram that is already in g and returns `omega^2` times the peak relative displacement. That product is pseudo-acceleration in g. The function does not divide by 9.81. `_cqc_midspan` converts the ordinate to metres with `S_d = (S_a * 9.81) / omega^2`. This pass did not recompute a record spectrum.

Rayleigh, implemented:

`a_M = zeta * 2 * omega_1 * omega_3 / (omega_1 + omega_3)`

`b_K = zeta * 2 / (omega_1 + omega_3)`

`ops.rayleigh(a_M, 0, 0, b_K)`

OpenSees v3.8.0 declares `Domain::setRayleighDampingFactors(alphaM, betaK, betaK0, betaKc)`. The script calls `ops.rayleigh(a_m, 0.0, 0.0, b_k)`, so the current-stiffness coefficient and the initial-stiffness coefficient are zero and the committed-stiffness coefficient is `b_k`. The function name is `rayleigh_committed`. The Rayleigh HTML manual returned 404 on 2026-12-02, so this note cites the header signature and that call, not a rendered manual page. The element assembly that multiplies `betaKc` by the last committed tangent was not re-opened. `zeta = 0.05` is the target at the elastic periods `T1` and `T3` after gravity. If fewer than three modes are returned, line 1211 sets `t3` to 0.3 times the last returned period. Two journal rows store a blank `T3`. After yield the coefficients stay at the elastic targets. The ratio on a yielded step is not re-identified.

Ground input: `ops.timeSeries("Path", 4, "-dt", dt_rec, "-filePath", series_path, "-factor", G_GRAV)` with `G_GRAV = 9.81`, then `UniformExcitation` pattern tag 4 in direction 2, global Y. The call has no `-prependZero` and no `-useLast`. The eleven stored series used here start at 0, so the missing prepend does not shift the first sample of this suite. The analysis end time is `dt_rec * (n - 1)`. A local helper `_ground_acc` would hold the last sample past the end. `run_nltha` does not call it. The file values are in g. The factor converts them to m/s².

## 12. Time integration

**Implemented call.** `ops.integrator("HHT", 0.9)`. The comment in `run_nltha` says the argument 1 is Newmark, and that a value below 1 adds high-frequency dissipation so the zero-tension kink does not throw the step off the softening branch.

OpenSees tag v3.8.0, `SRC/analysis/integrator/HHT.cpp`, implements the one-argument constructor as `beta = (2 - alpha)^2 / 4` and `gamma = 1.5 - alpha`. The call `ops.integrator("HHT", 0.9)` therefore requests `gamma = 0.6` and `beta = 0.3025`. Argument 1 gives `gamma = 0.5` and `beta = 0.25`, which is Newmark average acceleration. During iteration the equilibrium is formed at `t + alpha * dt`. Commit advances the remaining `(1 - alpha) * dt`. OpenSees `alpha = 0.9` matches the classical Hilber parameter `-0.1`, because `(1 - 2*(-0.1))/2 = 0.6` and `(1 - (-0.1))^2 / 4 = 0.3025`. A smaller OpenSees alpha dissipates more high-frequency response. Unconditional-stability statements for this integrator are statements about linear problems. The Path series is read at the domain time, so an iteration samples the ground motion at the alpha-weighted time. The repository does not write those update equations. The sentences above are the v3.8.0 source, read against this call. They are not a measurement of period elongation on the wall-frame.

What the source does control:

- Step `dt = 0.02` s, in batches of 10, while the remainder allows it.
- The setup before the loop uses `KrylovNewton` and `NormDispIncr` `1e-6` with 40 iterations. The loop replaces both before the first batch.
- Primary batch algorithm: `NewtonLineSearch`, type Bisection, `-tol` 0.8, `maxIter` 20, `minEta` 0.01, `maxEta` 1. The line-search tolerance is the ratio of the line-search function to its value at the full Newton step. It is not the analysis convergence tolerance. The test is set before the algorithm, in the batch and in `_one_step`.
- Primary batch test: `NormDispIncr`, tolerance `1e-6`, 25 iterations, `pFlag` 0. The norm type is omitted.
- On failure, `_one_step` tries `NormDispIncr` `1e-6` then `1e-5`, with `KrylovNewton`, `NewtonLineSearch`, `Newton`, and `ModifiedNewton`.
- Step length halves, down to `dt/256`, then grows by 1.25 after a success, capped at `dt`.
- Linear solver `UmfPack`, because P-delta makes the tangent unsymmetric.
- Process cap 180 s in `run_nltha_matrix.py`.

`NormDispIncr` is the norm of the displacement increment in metres and radians. It is not an energy tolerance. The energy test is mentioned in a comment and is not the test this loop uses.

A converged flag requires the integrator to reach the end of the record. The stored `convergence_test` is the loosest test that accepted a step, not a promise that the last attempted step met it.

## 13. Drifts the matrix stores

**Implemented.** `_history_edps`.

Interstorey drift ratio of the centre line:

`peak_column_isd = max |Delta u| / 3.3`

Dimensionless. The matrix copies this value into the column `peak_midspan_drift`.

In-plane diaphragm offset:

`peak_diaphragm_drift_m = max |u_mid - 0.5 (u_wall,left + u_wall,right)|`

Unit m. This is not the column interstorey drift.

`omega_d = pfa_mid / pfa_wall` when the wall peak is positive. The matrix names a related column `diaphragm_accel_amp`.

Percent error in `_write_errors`:

`100 * (model - reference) / |reference|`

on records where both runs converged. A failed reference drops the pair.

## 14. Code spectrum

**Implemented.** `ec8_se`. Elastic pseudo-acceleration in g. Type 1, soil B, as coded.

`eta = max(0.55, sqrt(10 / (5 + xi)))` with `xi` in percent.

`plateau = a_g * 1.2 * eta * 2.5`

Branches: below `T_B`, linear from `a_g S` up to the plateau. Between `T_B` and `T_C`, the plateau. Between `T_C` and `T_D`, plateau times `T_C/T`. Beyond `T_D`, plateau times `T_C T_D / T^2`.

At `xi = 5` and `a_g = 0.25` g, `eta = 1` and the plateau is `0.25 * 1.2 * 2.5 = 0.75` g. That is the formula. It is not a measured spectral ordinate of a record.

The docstring attributes the shape and the suite-factor check to EN 1998-1:2004 and tells the author to confirm the clause. Unverified as legal text.

Per-record scale: `SF = exp(mean(ln S_e - ln S_a))`, clipped to [0.50, 2.50], then one suite factor at least 1. The 0.35 g factor is exactly 1.40 times the 0.25 g factor. Stored design scales sit in the metadata CSV.

## 15. CQC error law

**Implemented.** No regression coefficients.

Two-degree model in `_midspan` and `_cqc_midspan`. Masses chosen so the uncoupled periods stay `T_w` and `T_d`:

`m_w = 1`, `K_w = omega_w^2`, `omega_w = 2 pi / T_w`

`m_d = alpha * (T_d/T_w)^2`

`K_d = s * alpha * K_w`

`M = diag(m_w, m_d)`

`K = [[K_w + K_d, -K_d], [-K_d, K_d]]`

Modes from `scipy.linalg.eigh`. Modal mass `phi^T M phi`. Participation `gamma = (phi^T M 1) / modal mass`. Spectral displacement `S_d = (S_a * 9.81) / omega^2` with `S_a` in g. The modal mid-span contribution is `gamma * phi_mid * S_d`.

CQC, Der Kiureghian form in `_rho_cqc`, equal damping:

`r = omega_i / omega_j`

`rho = 8 zeta^2 (1+r) r^{1.5} / ((1 - r^2)^2 + 4 zeta^2 r (1+r)^2)`

`zeta = 0.05`. When `r = 1`, numerator `8 zeta^2 * 2 * 1 = 16 zeta^2` and denominator `0 + 4 zeta^2 * 1 * 4 = 16 zeta^2`, so `rho = 1`.

The combined mid-span is `sqrt(sum_i sum_j rho_ij u_i u_j)`.

Percent error against the uncracked scale `s = 1`. Rigid scale is infinity: both masses sit on `K_w`.

Ductility adjustment, same function: `T_w,eff = T_w sqrt(mu)`, `rho_eff = rho/sqrt(mu)`, `alpha_eff = alpha * mu`. `K_d` is not reduced. `mu` is taken from the uncracked reference runs of the same matrix. The score is therefore not an independent prediction.

`R^2 = 1 - SS_res/SS_tot` can be negative when the predictor is worse than the mean of the observations. The appendage score is negative for that reason. RMSE is the root mean square residual in percentage points. `n = 44` is the number of medians, not the number of time-history rows.

The observation is a percent error of centre-line interstorey drift ratio. The predictor is a percent error of two-degree spectral displacement. They are compared only as percentages against the uncracked case. Thresholds stored beside the fit are the elastic two-degree curve at the median alpha 0.25885749504164896. They are not roots of the ductility-adjusted curve.

Do not call this predictive validation.

The stored JSON and `results/nltha_rom_errors.csv` were read on 2026-12-02. `fit()` was not called. The CSV has 231 rows. The 44 scored points are the rows with `reference == s8r_uncracked` and `edp == midspan_drift`. They match the JSON points. Each of `rigid`, `s8r_cracked`, `rom_xstrut`, and `rom_wlock` contributes 11 points. Intensity 0.25 g contributes 28 points and 0.35 g contributes 16. `bare_3s`, `dual_L2_3s`, `dual_L4_3s`, and `dual_L4_6s` contribute 8 points each, because both intensities and four models are present. `dual_L2_6s`, `dual_L3_3s`, and `dual_L3_6s` contribute 4 points each, because they have no 0.35 g rows. The pair count behind a median is 11 on 19 points, 10 on 20 points, 9 on 4 points, and 8 on 1 point. A pair enters only when both the model and the uncracked reference converged and the reference is finite and nonzero.

The same eleven records appear throughout. The 0.35 g motion is 1.40 times the 0.25 g motion of the same record. `mu` is the median peak steel strain of the converged uncracked runs of that archetype and intensity, divided by `EPS_Y = 500e3/200e6 = 0.0025`, and then floored at 1. Read-only values of that `mu`, to six decimals: `bare_3s` 2.071512 and 3.669871, `dual_L2_3s` 2.004661 and 5.014623, `dual_L2_6s` 3.406028, `dual_L3_3s` 3.622298, `dual_L3_6s` 3.638739, `dual_L4_3s` 2.542425 and 6.476417, `dual_L4_6s` 3.797411 and 5.943972. The second number is the 0.35 g case, where it exists. Model selection on these 44 points is in-sample. The points share records, buildings, and the reference runs that supply `mu`. A uniform scale cancels in a percent-error ratio, which is why the two intensities are still the same waveform shape.

Stored scores, reloaded from the JSON: appendage `R^2` −33.60497229330412, RMSE 125.95718711479286; `two_dof` 0.5820184473962993 and 13.843064991718975; `two_dof_code` 0.4855607163979989 and 15.357508445886506; `two_dof_ductility` 0.71535230005656 and 11.423719738844271. The selection rule stored in the file is the higher one-to-one `R^2` of median mid-span drift percent error. The defensible claim is that, on these stored medians, `two_dof_ductility` has the highest of the four in-sample scores. An earlier untracked run log records `R^2` 0.4280 on 37 points. The untracked retry log records `R^2` 0.6844 and RMSE 12.872 on 44 points. Those logs are older than the JSON. The JSON is the authoritative stored fit.

A held-out check would score the already chosen form on records or archetypes that were removed before selection, and it would write a new file. It would not call `fit()`, because `fit()` overwrites `results/error_law_fit.json`. That check was not run.

## 16. Equations that are easy to attribute and are not in the source

| Tempting equation | Status |
| --- | --- |
| A fitted line `error = a + b log alpha` | Not implemented. `fit()` has no free coefficient |
| HHT displacement update written out | The repository does not write it. Section 12 records the v3.8.0 one-argument constructor for this call |
| `MinMax` fails the Newton step | The source comment says that. OpenSees v3.8.0 returns success and zeroes the stress |
| Euler-Bernoulli diaphragm as the production model | Educational limit `phi = 0`. Production beam keeps shear |
| Confined wall web | The branch that looks like a test assigns `cover` |
| Newmark with `alpha = 1` as the run that was stored | The stored call is HHT 0.9 |
| Experimental error bars from a shake table | No such test is in the repository |
| Whole-building carbon or NSGA-II | Not in this repository |

## 17. A numerical example that does not need the matrix

Educational check of section 3. Pick `L = 6` m, `D = 18` m, `E_t = 1e9` N/m, `G_t = 1e9` N/m, `k = 5/6`, `q = 1` N/m.

Bending term: `5 * 1 * 6^4 / (384 * 1e9 * 18^3 / 12)`.

Shear term: `1 * 6^2 / (8 * (5/6) * 1e9 * 18)`.

Add them. Repeat at `q = 2`. `K_d` matches. These rigidities are not the vault. They only show the cancellation. The project numbers to quote for the building are the factors and the journal, not this toy `K_d`.

## Teaching readiness and remaining evidence gaps

Commit `32c8121eb29e03bcdcc2e54d5dc1acbf76381911`. This file records the equations the source implements and the OpenSees v3.8.0 behaviour read against the HHT and MinMax calls. The classification table lives in `B-diaphragm-rom-seismic.md`.

The Timoshenko cancellation, the two-mass CQC algebra, and the fibre sums are ready to teach from this file. The CQC scores are an in-sample ranking of four closed forms on 44 dependent medians. A lesson may compute `rho` at equal frequencies and may copy the four stored scores. A lesson may not call the ranking a validated predictor, and it may not call `fit()`.

The fibre lesson has to show three layers that a student will otherwise merge. The generator grid uses centroid tests and a cover law on every web fibre. `_lump_uniaxial` then collapses that grid to one fibre per lever arm and material. OpenSees receives the collapsed section. An Academy four-fibre exercise is a pedagogical section. It is not `column_fibers`.

Remaining gaps that change a number if closed: the licensed text of EN 1998-3 (A.9) and of the spectrum clause named in `ec8_se`; the hoop diameter, which is the anchor module's `HOOP_D` rather than a wall-frame constant; whether the beam spring should be `12 EI/L` or `6 EI/L`; a yielded-step check that the committed-stiffness Rayleigh term is the matrix the analyst thinks it is; and a held-out score of `two_dof_ductility` written to a new file. Spectra were not recomputed in the pass that wrote this section.
