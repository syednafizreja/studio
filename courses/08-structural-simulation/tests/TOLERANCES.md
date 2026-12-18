# Tolerances

Independent checks compare the teaching functions with closed forms. Solver checks compare a real run with those forms only where the idealisation is the same. A CalculiX B31 factor is not required to equal the Euler load.

| Check | Tolerance | Why |
| --- | --- | --- |
| Bar extension | exact 0.0008 m, solver absolute 1e-9 m | The axial theory is the closed form. |
| Bar and patch stress | relative 1e-6 on 80 MPa | Integration-point scatter in the Windows run was numerical noise. |
| Patch lateral displacement | absolute 1e-9 m on -2.4e-5 m | nu times the axial strain times the height. |
| King-post apex | absolute 1e-9 m on -0.00057 m | The plane truss and the restrained T3D2 shared this displacement. |
| Beam deflection | absolute 1e-9 m on 0.0064 m | Two Euler elements. Not B31. |
| Euler load | absolute 1 N on the analytical value | The page check. The B31 factor is a different column in the matrix. |
| B31 factor | not the Euler factor | The 50 to 5000 screen was withdrawn. Windows 2.22 printed 732.8435. Windows 2.24 printed 18.43138. Ubuntu 2.21 parsed a non-finite first factor. The buckling step has no `*CLOAD`. |
| NLGEOM tip | absolute 1e-5 m about 0.0008 m | Small-strain geometric change. Not a shell. |
| Newton steps | exact integer 5 | Residual evaluations of the scalar loop. |
| Portal base shear | absolute 1e-4 N on -10000 N | Equilibrium of the teaching frame. |
| Newmark half-period | absolute 1e-5 m about 0.002 m | OpenSeesPy 3.8.0.0 returned 0.001993346364238799 m. That is inside this band and is not the teaching Newmark. |
| Oscillator period | relative 1e-6 | fullGenLapack. The default ARPACK solver refuses one mode on one free degree of freedom. |
| Teaching pulse | absolute 1e-12 m against the snapshot | OpenSees UniformExcitation against the teaching Newmark. Not a ground-motion record. |
| Steel01 stresses | relative 1e-4 | The probe against the teaching bilinear path, when OpenSeesPy imports. |

A missing executable skips the solver test. The skip is not a pass of that solver.
