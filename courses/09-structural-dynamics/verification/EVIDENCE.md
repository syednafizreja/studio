# Evidence

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.

This course separates five claims.

Mathematical derivation. The lessons derive the scalar equation, the base-excited equation, the shear matrix, the eigenproblem, SRSS, CQC, the Rayleigh coefficients, and the Newmark updates. A derivation is not a test.

Code verification. `python -m pytest` and `node --test` compare the educational Python with closed forms and with the JavaScript twin. OpenSeesPy is compared only where the idealisation is the same truss or the same shear stack, and only when the package imports.

Numerical solution verification. The constant-force Newmark error is shown at 4, 20, and 80 steps. The central-difference stability limit is shown by one stable step and one unstable step. A falling error on a smooth linear force is not a certificate for a yielding step.

Physical validation. No experiment is reported. Agreement of two programs on one formula is not validation. A synthetic file is not a recorded earthquake.

Research reproduction. The diaphragm, diagrid, NiTi, and shell studies are not rerun. Design-code compliance is not claimed. One finished analysis is not a seismic assessment.

A refused plastic demand stays refused. Its displacement is not filled in.
