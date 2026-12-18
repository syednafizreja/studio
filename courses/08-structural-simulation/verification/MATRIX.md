# Verification matrix

Verification asks whether the discrete model was solved as written. Validation would compare that model with a measurement on a physical specimen. This course has no specimen. A passing row is not experimental validation, not a code check, and not a certificate.

Two calculations are kept apart.

- Independent verification uses `academy_sim` and `js/sim.js`. Those functions do not call CalculiX or OpenSeesPy.
- Solver execution is a real `ccx` or OpenSeesPy run. The CalculiX numbers are Windows `ccx_static.exe`, CalculiX 2.22, built Sun Aug 4 19:39:24 2024, unless the row says otherwise. The OpenSeesPy numbers are Windows OpenSeesPy 3.8.0.0. A fresh import is compared with the analytical column inside the stated tolerance. The test does not lock every printed digit of one build.

| What was checked | Calculation | Analytical result | Numerical result | Tolerance | Remaining limitation |
| --- | --- | --- | --- | --- | --- |
| Bar tip displacement | Independent: P L / (E A). Solver: one T3D2, transverse restraints, `bar_truss.inp` | 0.0008 m | 8.000000E-04 m | 1e-9 m | The 3D truss has restraints the 1D bar does not. |
| Bar stress | P / A, and the sxx column of `*EL PRINT` | 80 MPa | 8.000000E+07 Pa | relative 1e-6 | Eight integration points agreed at the printed digits. |
| Bar reaction equilibrium | Force balance, and the printed fx at the fixed node | -40000 N | -4.000000E+04 N | 0.01 N | Positive is +x on the bar. |
| Patch axial displacement | Same uniaxial idealisation, `patch_cps3.inp` | 0.0008 m | 8.000000E-04 m | 1e-9 m | CPS3 is plane stress, not a shell. |
| Patch lateral displacement | -nu times axial strain times 0.2 m, nu = 0.3 | -2.4e-5 m | -2.400000E-05 m | 1e-9 m | A different nu changes this and not the truss. |
| Patch stress | 40 kN over 0.0005 m squared | 80 MPa | 8.000000E+07 Pa | relative 1e-6 | Two triangles, constant stress. |
| King-post apex | Plane truss, and T3D2 `kingpost.inp` | -0.00057 m | -5.700000E-04 m | 1e-9 m | Inclined-member stress output is not the scalar member force. OpenSeesPy 3.8.0.0 truss also matched this apex. |
| King-post vertical reaction | Joint equilibrium, and the printed fy | 6000 N | 6.000000E+03 N | 0.01 N | Both supports carried 6 kN. |
| Simply supported beam | Two Euler elements and P a^2 b^2 / (3 E I L) | 0.0064 m down, reactions 8000 N and 4000 N | teaching function, same values | 1e-9 m and 0.01 N | Not a CalculiX B31 model. |
| Cantilever | P L^3 / (3 E I) | 0.0048 m down | OpenSeesPy 3.8.0.0 elasticBeamColumn Linear, tip uy -0.0048 m | 1e-9 m | Positive OpenSees uy is upward. The teaching function is the independent check. |
| Mesh content | One element versus two, with the node under the load | reactions 8 kN and 4 kN only with the node | teaching mesh | exact for this load position | One element cannot represent the shear kink. |
| Euler column | pi^2 E I_weak / L^2 | 1028083.7917801418 N | teaching function | 1 N | Shear and imperfections are absent. |
| B31 buckling factor | `column_buckle.inp`. The 1000 N `*CLOAD` is in the static step. The `*BUCKLE` step has no `*CLOAD`. | Euler load above, not a target for this deck | Windows 2.22 first factor 0.7328435E+03. Ubuntu calculix-ccx 2.21 on the GitHub runner for d50956e parsed a non-finite first factor. Windows 2.24 `ccx_i4_static` printed 18.43138, with later factors about 4.5e16. | The 50 to 5000 screen was withdrawn. A finite factor from this deck must not be read as the Euler factor of about 1028. A non-finite factor is not a load. | The three builds do not agree because the buckling step does not scale a defined reference load. This row is exploratory. The Course 10 S8R plate is the buckling comparison that uses a load inside `*BUCKLE`. |
| NLGEOM bar | `bar_nlgeom.inp` against the linear tip | 0.0008 m | 7.995205E-04 m | 1e-5 m | Geometric nonlinearity at small strain. No plasticity and no shell. |
| Newton residual | Scalar k u + c u^3 = P | residual below 1e-12 in 5 evaluations | teaching function, 5 steps | exact count | Not a CalculiX increment. |
| Portal equilibrium | Sum of horizontal reactions | -10000 N | OpenSeesPy 3.8.0.0 base shear -10000 N. Drift matched the teaching frame. | 1e-4 N | Small-displacement Euler theory. Not a CalculiX B31 frame. |
| Oscillator period | 2 pi sqrt(m/k) | 0.19869176531592203 s | OpenSeesPy 3.8.0.0 fullGenLapack, omega squared 1000 | 1e-9 s | The default ARPACK solver refused one mode on one free degree of freedom. Not a portal frequency. |
| Step-force time integration | Exact (F/k) (1 - cos omega t) at T/2 | 0.002 m | OpenSeesPy 3.8.0.0 Newmark, 20 steps, 0.001993346364238799 m. The teaching Newmark stays within 1e-6 m of 0.002 m. | 1e-5 m | The solver step and the teaching Newmark are not the same recurrence. Zero damping. |
| Teaching pulse | Half-sine 0.5 m/s^2 for 0.2 s, 40 steps | teaching Newmark end in the snapshot | OpenSeesPy 3.8.0.0 UniformExcitation matched that end within 1e-12 m | 1e-12 m | Not a ground-motion record and not a code spectrum. |
| Bilinear path | Steel01 parameters Fy, E, b = 0.02 | 253 MPa then -147 MPa | OpenSeesPy 3.8.0.0 Steel01 matched both stresses | relative 1e-4 | Not NiTi. Not the portal elements. |
| Singular truss | `singular.inp`, and `solve_linear` on a zero pivot | no solution | Windows 2.22: empty `.dat`, log says the scaled right-hand side became too small, status 0. Ubuntu 2.21 on the same runner: status 0, and stdout did not contain that phrase. | no displacement table | The teaching solver raises and adds no spring. Exit status 0 is not a success. The phrase is not the cross-build check. |
| Shell S4 | `shell_s4.inp` | no Euler or plane-stress target | node 3 uz -3.900780E-03 m | the run must finish | One flat element. Not the Course 06 shell. Not the patch. |
| Units | Dataset convention | m, N, kg, Pa | the same numbers in the decks | a mixed millimetre model is a different problem | Poisson's ratio does not scale the truss. |

Model sensitivity sits in the buckling row and the beam-mesh row: a restraint change and a missing node change the model, not the arithmetic. Result interpretation is the rule that `.dat` outranks a colour. The analytical VTK is not a CalculiX field.
