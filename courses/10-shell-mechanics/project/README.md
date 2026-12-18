# Course 10 project

The page does not run CalculiX or Gmsh. Paths are resolved from the script file. `python/render_pages.py` writes the lessons and laboratories. It does not write this runner. If `project/run_project.py` is missing, or if it is not the maintained script, the generator stops.

```
python -I path/to/project/run_project.py
python -I path/to/project/run_project.py --check
python -I path/to/project/run_project.py --solve
python -I path/to/project/run_project.py --all
```

No arguments prints the analytical set and does not launch a solver. `--check` prints the two-cable joint, solves the teaching cable net, prints the teaching `N_cr` and the beam tip, and says whether `ccx` is available. It writes `cable_net_nodes.csv`, `cable_net_cables.csv`, and `cable_net.svg` under `project/out/`. `--solve` runs the S4 cantilever plate and the Scordelis roof when `ccx` is found, and writes displacement VTU files under `project/out/`. `--all` also runs the simply supported S8R plate on meshes of 8, 12, 16, and 24 divisions. `project/out/` is gitignored.

Set `CCX` to the executable. On this machine that file is `ccx_i4_static.exe` from CalculiX 2.24, outside the repository. A path with spaces is one argument. Ubuntu provides `ccx`. See the Course 08 project brief for the PowerShell lines. Python packages used here are the Course 10 and Course 08 test environments: pytest, and Gmsh 4.15.2 when a mesh is built. Do not install them globally for this script.

## Two cables

Supports 2 m apart, force density 500 N/m, downward load 200 N. The joint is at midspan and z = -0.2 m, and the residual is numerical zero. This is one free joint on two cables. It is not a cable net and not a shell.

## Cable net

`teaching_cable_net` is a 4 by 4 grid of nodes at 1 m spacing. The twelve boundary nodes stay fixed, including z = 0. The four internal nodes, numbered 5, 6, 9, and 10, are free. Each of the nine cells has the grid edges and one diagonal, 33 cables in all, each with force density 500 N/m. Each free node carries (0, 0, -200) N.

The force-density matrix is partitioned into free and fixed nodes and solved for x, y, and z. On this net the free coordinates are:

| Node | x (m) | y (m) | z (m) |
| --- | --- | --- | --- |
| 5 | 1 | 1 | -0.123077 |
| 6 | 2 | 1 | -0.107692 |
| 9 | 1 | 2 | -0.107692 |
| 10 | 2 | 2 | -0.123077 |

The one-way diagonals break four-fold symmetry, so the nodes on one diagonal sag more. Every cable length is positive and every tension `q L` is positive. The peak residual is about 6.8e-13 N. A negative force density is refused. A free node with no cable makes the matrix singular and the solve stops.

The CSV and the SVG are written by that Python solution. The SVG draws the initial plan and the form-found shape. The page does not compute either. A form-found cable net can later be used as a geometry for a shell model. It is not itself a shell: it has no bending stiffness, and equilibrium of the net does not prove that a shell on the same nodes is adequate.

## S4 cantilever

Length 1 m, width 0.05 m, thickness 0.01 m, E = 200 GPa, Poisson ratio 0, tip load 10 N downward. Gmsh quads, CalculiX S4, left edge fixed in all six degrees of freedom, normal +z from the counterclockwise node order. The beam tip is -0.004 m. The solver tip stays within 1 percent of that value. Poisson ratio is 0 so the plate rigidity is the beam `EI`. This is bending of a shell section, not the CPS4 strip and not a buckling load. `plate.vtu` stores `displacement_m` on the nodes. Coordinates are not magnified.

## Scordelis roof

The deck is `calculix/scordelis_n4.inp`: S8R, E = 4.32e8 Pa, Poisson ratio 0, thickness 0.25 m, gravity 1 in the -z direction. The course target is 0.3024, the MacNeal and Harder normalisation used by the course, not the other citation 0.3086. CalculiX 2.24 again placed the most negative vertical displacement within 0.005 m of -0.3024. Element normals from the corner order agree with one another. The static roof does not establish shell buckling. `scordelis_n4.vtu` stores the printed nodal displacement.

## Square plate buckling

Simply supported square plate, side 1 m, thickness 0.01 m, E = 200 GPa, Poisson ratio 0.3. Gmsh quads are promoted to S8R. All edge nodes have w = 0 and the rotations stay free. The edge x = 0 has u = 0, so that edge stays straight and carries the reaction to the compressive line load. One node, the origin, has v = 0. That single restraint removes the remaining in-plane rigid motion. Holding v = 0 along the whole edge y = 0 would also stop the Poisson expansion of the unloaded edge, which is a stronger restraint than the Navier idealisation. The reference compression is 1 MPa on the edge x = 1, introduced as a consistent quadratic nodal force inside `*BUCKLE`. The reference line load is 10000 N/m and the total force is 10000 N.

The deck asks for four factors. On this CalculiX 2.24 build, asking for one factor sometimes returned a higher mode that was not the centre half-wave. The reported value is the lowest factor, and the mode is the first displacement block after the factor heading. Its largest transverse component is near the centre. The amplitude is the solver normalisation, not a measured displacement.

The independent value is `plate_ncr`, which is `4 pi^2 D / a^2` for one half-wave in each direction. `N_cr` is 723048 N/m. The critical line load is the factor times the reference line load of 10000 N/m. The critical stress is the factor times 1 MPa. On CalculiX 2.24:

| Mesh | Elements | Nodes | Lowest factor | Critical line load | Relative error |
| --- | --- | --- | --- | --- | --- |
| 8 by 8 S8R | 64 | 225 | 71.54751 | 715475 N/m | -0.01047 |
| 12 by 12 S8R | 144 | 481 | 71.67249 | 716725 N/m | -0.00874 |
| 16 by 16 S8R | 256 | 833 | 71.67924 | 716792 N/m | -0.00865 |
| 24 by 24 S8R | 576 | 1825 | 71.67884 | 716788 N/m | -0.00866 |

The absolute error falls from the 8 by 8 mesh to the 16 by 16 mesh. The 24 by 24 mesh is not closer than the 16 by 16 mesh. The sequence is not monotonic, and it is not treated as one. An S4 probe with segment-wise nodal forces, on an earlier support set, gave factors about 98.9 and 107.5 and moved away from the formula as the mesh was refined. S4 was not adopted. Holding only two points, instead of the straight loaded edge, gave a factor about 79.4 on an 8 by 8 S8R probe. The support set is part of the result.

A linear eigenvalue is the load multiplier on this perfect geometry. It is not an imperfect collapse load and not an experimental capacity.

## The old column deck

`column_buckle.inp` in Course 08 is not this plate. Its buckling step has no reference load. Do not quote its factor as Euler or as this `N_cr`.

## Limits

No ParaView window was opened. No specimen was tested. Solver warnings that contain `*ERROR` or `*WARNING` fail the buckling check. The OpenSees-style zero-length note does not apply to these shells.
