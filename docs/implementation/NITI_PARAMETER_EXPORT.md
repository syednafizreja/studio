# Parameter export and calibration provenance

`academy_opt.niti_export` writes a JSON record and a Tcl file from a `NiTiParams` object. The Tcl file is what the OpenSees model sources. The eight material values are E, eps_L, sigma_Ms, sigma_Mf, sigma_As, sigma_Af, H_f, and H_r. H_f is sigma_Mf minus sigma_Ms. H_r is sigma_As minus sigma_Af. The C++ factory rejects a set in which those identities fail. It does not clip the values.

The identified case uses `holdout_amplitudes`. The training cycle is synthetic and noiseless, amplitude 0.03. The holdout amplitude is 0.045. On the classroom truth the fit returns sigma_Ms = 379.9999999999356 MPa and sigma_Af = 109.99999999999741 MPa, with training RMSE 4.149415346078253e-11 MPa. E, eps_L, H_f, and H_r stay fixed. The provenance label is synthetic teaching data, not experimental measurements.

The sensitivity set is deterministic:

| Case | sigma_Ms, MPa | Peak base shear, N | Maximum absolute fraction | Closed brace energy, J |
| --- | ---: | ---: | ---: | ---: |
| Classroom | 380 | 31277.761458488865 | 0.15674311758729587 | 3807.172164875569 |
| Identified synthetic | 379.9999999999356 | 31277.761458483852 | 0.156743117587322 | 3807.1721648753055 |
| sigma_Ms plus 40 MPa, H_f held | 420 | 34386.88287583367 | 0.1405147992560132 | 3821.9669862763785 |

The identified structural response matches the classroom response because the noiseless fit recovers the classroom thresholds. The 40 MPa shift changes the peak shear and the transformation range. This set is not a reliability assessment. The whole-history common-mode offset ensemble is not used as a confidence distribution.
