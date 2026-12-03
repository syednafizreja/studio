# Tolerances

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.

A browser check and the Python snapshot may differ by 1e-8 plus 1e-9 times the larger magnitude. That band is for a shared formula, not for two different idealisations.

Hand values used as exact targets:

- Undamped half-period displacement: -0.01 m.
- Energy at release: 50 J.
- Resonant amplitude at zeta 0.05: 0.01 m. Amplification: 10.
- Constant-force displacement at half a period: 0.002 m.
- Shear static solution: 0.002 m and 0.003 m.
- Effective mass sum: 2000 kg.
- Flexible diaphragm: 0.00112 m and 0.00352 m. Rigid: 0.0016 m.
- Plastic residual from 0.02 m: 0.015 m.
- Refused demand: 3000 N unbalanced, and no displacement.

Mode 1 alone on the equal static forces sits about 0.065 mm above the 3 mm roof. The full modal sum matches 3 mm. The gap is required to be positive and below 0.1 mm.

Rayleigh damping is 0.05 at both anchor frequencies. At the geometric mean the gap from 0.05 is required to exceed 0.001 and stay below 0.02.

An OpenSees comparison, when the library imports, uses a relative tolerance of about 1e-6 on the shear frequencies and an absolute tolerance of 1e-5 m on the 20-step oscillator. A different frame idealisation is not given that tolerance.
