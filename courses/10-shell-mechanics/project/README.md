# Course 10 project

The page does not run CalculiX or Gmsh. Paths are resolved from the script file.

```
python -I path/to/project/run_project.py
python -I path/to/project/run_project.py --check
python -I path/to/project/run_project.py --solve
python -I path/to/project/run_project.py --all
```

No arguments prints the analytical set and does not launch a solver. `--check` prints the two-cable joint, the teaching `N_cr`, the beam tip, and whether `ccx` is available. `--solve` runs the S4 cantilever plate and the Scordelis roof when `ccx` is found, and writes displacement VTU files under `project/out/`. `--all` also runs the simply supported S8R plate buckling check on 8 by 8 and 12 by 12 meshes. `project/out/` is gitignored.

Set `CCX` to the executable. On this machine that file is `ccx_i4_static.exe` from CalculiX 2.24, outside the repository. A path with spaces is one argument. Ubuntu provides `ccx`. See the Course 08 project brief for the PowerShell lines. Python packages used here are the Course 10 and Course 08 test environments: pytest, and Gmsh 4.15.2 when a mesh is built. Do not install them globally for this script.

## Two cables

Supports 2 m apart, force density 500 N/m, downward load 200 N. The joint is at midspan and z = -0.2 m, and the residual is numerical zero. This is one free joint on two cables. It is not a shell and not a complete form-finding system.

## S4 cantilever

Length 1 m, width 0.05 m, thickness 0.01 m, E = 200 GPa, Poisson ratio 0, tip load 10 N downward. Gmsh quads, CalculiX S4, left edge fixed in all six degrees of freedom, normal +z from the counterclockwise node order. The beam tip is -0.004 m. The solver tip stays within 1 percent of that value. Poisson ratio is 0 so the plate rigidity is the beam `EI`. This is bending of a shell section, not the CPS4 strip and not a buckling load. `plate.vtu` stores `displacement_m` on the nodes. Coordinates are not magnified.

## Scordelis roof

The deck is `calculix/scordelis_n4.inp`: S8R, E = 4.32e8 Pa, Poisson ratio 0, thickness 0.25 m, gravity 1 in the -z direction. The course target is 0.3024, the MacNeal and Harder normalisation used by the course, not the other citation 0.3086. CalculiX 2.24 again placed the most negative vertical displacement within 0.005 m of -0.3024. Element normals from the corner order agree with one another. The static roof does not establish shell buckling. `scordelis_n4.vtu` stores the printed nodal displacement.

## Square plate buckling

Simply supported square plate, side 1 m, thickness 0.01 m, E = 200 GPa, Poisson ratio 0.3. Gmsh quads are promoted to S8R. All edge nodes have w = 0 and the rotations stay free. The edge x = 0 has u = 0. The edge y = 0 has v = 0. The reference compression is 1 MPa on the edge x = 1, introduced as a consistent quadratic nodal force inside `*BUCKLE`. The reference line load is 10000 N/m and the total force is 10000 N.

The independent value is `plate_ncr`, which is `4 pi^2 D / a^2` for one half-wave in each direction. On CalculiX 2.24 that comparison was:

| Mesh | Factor | Critical line load | Ratio to N_cr |
| --- | --- | --- | --- |
| 8 by 8 S8R | 71.87273 | 718727 N/m | 0.9940 |
| 12 by 12 S8R | 71.68309 | 716831 N/m | 0.9914 |

`N_cr` is 723048 N/m. The critical stress is the factor times 1 MPa. The mode table used for the shape is the last displacement block, the one printed after the eigenvalue. Its largest transverse component is near the centre, and the in-plane components there are negligible beside it. The amplitude is the solver normalisation, not a measured displacement. `buckling_mode` in the VTU is that shape.

The 12 by 12 mesh is slightly farther from `N_cr` than the 8 by 8 mesh. Two nearby factors are not a convergence proof and not a physical validation. Both are within 1 percent of this perfect-plate formula. An S4 probe of the same supports, with segment-wise nodal forces rather than the quadratic consistent load, gave factors about 98.9 and 107.5 and moved away from the formula as the mesh was refined. S4 was not adopted. Fixing only two rigid-body points, instead of holding the loaded edge straight, gave a factor about 79.4 on an 8 by 8 S8R probe. The support set is part of the result.

A linear eigenvalue is the load multiplier on this perfect geometry. It is not an imperfect collapse load and not an experimental capacity.

## The old column deck

`column_buckle.inp` in Course 08 is not this plate. Its buckling step has no reference load. Do not quote its factor as Euler or as this `N_cr`.

## Limits

No ParaView window was opened. No specimen was tested. Solver warnings that contain `*ERROR` or `*WARNING` fail the buckling check. The OpenSees-style zero-length note does not apply to these shells.
