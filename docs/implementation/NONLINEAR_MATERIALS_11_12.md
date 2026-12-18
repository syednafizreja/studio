# Courses 11 and 12, constitutive identification

This note is later than the Course 08 to 10 solver record. It does not change those results.

## Model that is actually integrated

`niti_update` is an isothermal, rate-independent, one-dimensional signed-martensite step. The only stored history variable is `z` in [-1, 1]. Stress is `E * (strain - eps_L * z)` in MPa. Forward transformation starts at `sigma_Ms + H_f * |z|`. Reverse transformation starts at `sigma_Af + H_r * |z|`. Defaults are E = 40000 MPa, eps_L = 0.06, sigma_Ms = 380 MPa, sigma_Mf = 450 MPa, sigma_As = 180 MPa, sigma_Af = 110 MPa.

The update is a closed branch calculation, not an iterative plasticity loop. `MaterialPoint.advance` replaces the stored point only by returning a new object. A rejected input leaves the previous point as it was.

The algorithmic tangent on a transforming branch is `E * H / (E * eps_L + H)`. On an elastic branch it is E. A central difference on the linear branch is exact until roundoff. A central difference that straddles the forward threshold is not used as a tangent check. A one-sided difference that stays on the elastic side of that threshold recovers E.

The closed integral of stress d(strain) is net work in MPa, which is MJ/m^3. Repeating a cycle does not change the parameters. The model has no fatigue damage and no degradation.

Temperature and rate are not arguments of the update.

Auricchio and Sacco (1997), doi:10.1016/S0020-7462(96)00130-8, Auricchio and Lubliner (1997), doi:10.1016/S0020-7683(96)00232-6, Auricchio and Taylor (1997), doi:10.1016/S0045-7825(96)01232-7, and Auricchio and Sacco (1999), doi:10.1016/S0045-7825(98)00285-0, are published one-dimensional SMA formulations. This Academy update is not a claim that those papers were reproduced equation by equation.

## Data

`teaching_protocols` writes monotonic, unload, partial, and two-amplitude histories. The provenance string is "Synthetic teaching data, not experimental measurements." Missing stress is refused. Duplicate sequence numbers are refused. Rows are not sorted.

There is no experimental NiTi coupon in this release.

## Identification and uncertainty

`fit_two_thresholds` uses `scipy.optimize.least_squares` on sigma_Ms and sigma_Af. H_f and H_r stay fixed. E and eps_L stay fixed. Residuals are divided by the peak absolute stress.

`holdout_amplitudes` fits a noiseless 0.03 cycle and scores a noiseless 0.045 cycle. On this model both errors are numerical zeros and the thresholds return to 380 MPa and 110 MPa. That is recovery of the generator, not a prediction of a specimen.

A forward-only path has a much smaller singular value for sigma_Af than a closed cycle. The two thresholds are not separated by loading alone.

`whole_history_offset_ensemble` adds one stress offset to every point of a synthetic history and refits. The old name `cycle_bootstrap` still calls that function and is not a bootstrap of repeated cycles. The offset is a common-mode bias. It shows how a level shift moves the two thresholds. It does not estimate a population and it is not a confidence interval.

`stress_envelope` draws three deterministic threshold shifts. It is a sensitivity band, not a probability interval.

The algorithmic tangent is the slope of the discrete branch at fixed prior z. A central difference uses that same z on both sides. On the elastic line, on a partial forward branch, on a forward step from an existing positive fraction, on partial reverse of a positive fraction, on partial reverse of a negative fraction, after reverse has returned to austenite, and on the saturated forward line, the absolute gap at a step of 1e-6 stays under 1e-4 MPa when the probes do not cross a corner. After a completed reverse, and on the saturated line, that slope is E. The reverse plateau uses `E H_r / (E eps_L + H_r)`. The forward plateau uses the same expression with H_f.

`calibrate_then_search` fits the two thresholds and passes that parameter object into `run_wire_nsga`. The search does not rebuild the classroom defaults afterwards. Using a fitted object does not make the front a robust design.

Wire energy in joules is the closed-loop work in MPa, times 1e6, times volume in m^3. Area in mm^2 is multiplied by 1e-6 to become m^2. Force in newtons is peak stress in MPa times area in mm^2. That energy is not a damper rating and not a fatigue life.

A closed cycle separates sigma_Ms from sigma_Af. Changing the Jacobian step from 0.1 MPa to 10 MPa does not rearrange that two-column rank. Two visible columns do not identify E, eps_L, or the hardening slopes.

## Wire search

Variables are length in metres, area in mm^2, and strain amplitude. Density is 6450 kg/m^3. Objectives are mass and minus the cycle energy, both minimised. The force gap is `400 N - peak_stress_MPa * area_mm2`, feasible at or below zero. NSGA-II uses population 12, 8 generations, and seed 11. The same seed repeats the front. The front is a set of alternatives. It is not a selected design.

The Python update is not called by OpenSees or CalculiX. SelfCentering and Steel02 remain different hysteresis models.

## What this release does not do

It does not add a lesson or a laboratory. It does not predict fatigue life. It does not supply a three-dimensional constitutive law. It does not validate a physical specimen.
