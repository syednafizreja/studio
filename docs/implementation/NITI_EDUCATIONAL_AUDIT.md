# Nonlinear structural mechanics educational audit

The existing Course 11 law is a one-dimensional isothermal signed-martensite update. z lies in [-1, 1]. Stress is E (strain - eps_L z). Forward and reverse branches have their own thresholds and hardening. The classroom values are E = 40000 MPa, eps_L = 0.06, sigma_Ms = 380 MPa, sigma_Mf = 450 MPa, sigma_As = 180 MPa, sigma_Af = 110 MPa, H_f = 70 MPa, H_r = 70 MPa.

What a learner could not previously do:

- send that update into a structural finite-element equilibrium iteration
- see the committed fraction survive a rejected trial
- compare a structural loop with the brace loop
- carry a fitted threshold into a solver parameter file

What this release adds, without a new lesson or laboratory:

- Course 07 lesson 06 states the Newton chain and the consistent tangent.
- Course 07 lesson 07 shows the braced truss and a browser drawing of stored reference data. The drawing does not run C++ or OpenSees.
- Course 09 lesson 20 separates the quasi-static brace study from the oscillator project and states that the brace run is a Tcl interpreter, not OpenSeesPy.
- Course 11 lessons 18 and 19 state the material contract and the difference between brace force and base shear.
- Course 12 lesson 20 states the export path and the deterministic sensitivity numbers.

Limits that stay explicit: one-dimensional, isothermal, rate independent, no temperature evolution, no fatigue, no cyclic degradation, no three-dimensional transformation law, no experimental validation. The diagrid fuses remain SelfCentering or Steel02. Agreement of copied parameters is not a shared implementation. The new adapter is a different path, and it is claimed only where the conformance and solver comparisons pass.
