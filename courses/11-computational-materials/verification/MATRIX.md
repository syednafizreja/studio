# Verification matrix

Educational text CC BY 4.0.

| Check | Quantity | Gate | What it does not prove |
| --- | --- | --- | --- |
| Bar | 50 MPa, strain 0.00025, extension 0.0005 m | exact classroom arithmetic | a physical coupon |
| Elastic matrix | symmetry of the 3D, plane-stress, and plane-strain maps | boolean | a shell section |
| Energy | 0.00625 MJ/m^3 | exact triangle | dissipation |
| Plasticity | stress 257.1428571428571 MPa and yield residual below 1e-9 MPa | consistency | Steel02 |
| History | both gaps above 1 MPa | two paths, one strain | a measured Bauschinger effect |
| Return map | z at 0.02 and saturation at 0.08 | branch tests, including z outside [-1, 1] | a 3D transformation |
| Tangent | relative error 1.8504164817172542e-10 | below 1e-7 on four states at h = 1e-7 | every strain, and not the corner |
| Dissipation | coarse -0.5611336032388654 and fine -1.700029006457271e-15 | fine value at least -1e-9 | a theorem or a calorimeter |
| Identification | sigma_Ms within 1e-6 of 380 on noiseless data | one parameter, H_f fixed | an experiment |
| Uncertainty | stored miss counts 2 and 3 | transcription, not a rerun | calibrated coverage |
| Spring | forces at 0.02 m and static displacements | residual below 1e-6 N | the diagrid campaign |

Tolerances are absolute unless a relative tangent error is named. They were not opened to hide a failed branch.
