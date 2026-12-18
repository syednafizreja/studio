# Verification matrix

Analytical rows come from `academy_shell.snapshot`. Solver rows are the local CalculiX 2.23 record in EVIDENCE.md. A skip of ccx is not a row of results.

| Check | Calculation | Reference | Result | Tolerance | Limitation |
| --- | --- | --- | --- | --- | --- |
| Tripod equilibrium | solve_network, q = 1 N/m, load -3 N | (1, 2/3, 1) m | matches to 1e-12 m | residual under 1e-9 N | Educational sign of q. Not ShellForm. |
| Cable equilibrium | three edges, q = 2, 1, 2 N/m | left node (0.5, 0, -0.5) m | residual 0 N | 1e-9 N | Not a shell surface. |
| Cylinder curvature | kappa_2 = -1/R, H = kappa_2/2 | -0.25 and -0.125 per metre | exact | exact | Sign follows the convex normal. |
| Sphere curvature | K = 1/R^2 | 0.0625 per square metre | exact | exact | Outward normal, both principals negative. |
| Edge scale | sqrt(R t) | 0.2 m | exact | exact | A length, not a moment. |
| Stiffness ratio | D/C = t^2/12 | 1e-4/12 square metres | exact | 1e-12 | Isotropic mid-surface. |
| Vessel resultants | N = p R and p R/2 | 2e5 and 1e5 N/m | exact | exact | Closed cylinder, not a short FE model. |
| Radial membrane displacement | strain times R at nu = 0 | 2.0e-4 m | exact | exact | Not a CalculiX displacement. |
| Plate N_cr | 4 pi^2 D / a^2 | about 7.230e5 N/m | snapshot | 1e-2 N/m | Navier mode. Book not re-opened. |
| Zoelly pressure | classical perfect sphere | about 6.052e6 Pa | snapshot | 1e-2 Pa | Not a test, not a CalculiX factor. |
| Arch peaks | 4000 samples | 0.2 m above 0.18 m | snapshot | 1e-3 N | Stress-free at each rise. Not a shell mode. |
| Newton load | 12 corrections to 1000 N | 1000 N | within 1e-6 N | 1e-6 N | One step is about 988.93 N and is not this row. |
| Cantilever tip | beam formula and S8R | -0.001 m | solver within 1 percent | 1 percent | nu = 0 strip. Not a curved shell. |
| Reaction balance | sum of root RF z | +10 N | solver | 1e-4 N | Balance is not a stiffness proof. |
| Scordelis n = 2 and n = 4 | whole-roof S8R | 0.3024 | both within 5 percent, n = 4 closer | 5 percent | Numerical target. Not an experiment. |
| NLGEOM strip | same 10 N | linear tip | within 1e-4 relative | stated in the test | Does not demonstrate geometric nonlinearity. |
| Unidentified plate and strip *BUCKLE | not shipped | classical loads | not recovered | none | Identification failed. Not a capacity. |
| S8R square plate *BUCKLE | generated deck, 8 to 24 divisions, w = 0 on edges, u = 0 on x = 0, v = 0 at one node | plate_ncr about 7.230e5 N/m | CalculiX 2.24 lowest factors about 71.55 to 71.68 | relative error under 0.02 | Perfect-geometry eigenvalue. 24 by 24 is not closer than 16 by 16. Not a collapse load. |
| Normals and aspect | cylinder_patch | crown normal z = 1 | exact | exact | Parameter grid, not S8R. |
| Gmsh | not executed | no invented count | reported absent if missing | n/a | Optional. |

No row is experimental validation.
