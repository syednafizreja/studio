# Structural simulation, Courses 07 to 10

This note records the local solver workflows added after pull request 9. Older verification notes stay as they were written.

## Pull request 9

The public page had shown an older head. Git data did not.

- Feature branch and `refs/pull/9/head`: `fb7f90a2f6f4a6e847aa3072fbf1f9c3055f0616`
- Parent of that commit: `f24766b410b7c80002578a9c88d9908492bba977`
- Tree of that commit: `bfd376257fb76726a2e577bc62613ee16ff2db6c`
- Merge commit on `main`: `43bbba9619199625fc39cab11a4bbcf7a85d3808`
- Merge parents: `eda0004c9e78b0aef675f3893aae45323c0e1026` and `fb7f90a`
- Lesson checks on `fb7f90a` succeeded before the merge (runs 50230982896 and 50230977894).
- Pages run 50232404914 and main test run 50232406699 succeeded for `43bbba9`.
- The clean worktree `C:\Users\ASUS\Research\studio-implementation-2026-12-17\main-clean` fast-forwarded to `43bbba9`.

The 259-test report and the full-field beam error are in that merge. This branch starts from it.

## Toolchain used on this machine

Windows 10.0.26300.

| Tool | Version | Path or result |
| --- | --- | --- |
| Python | 3.12.15 | `C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test\Scripts\python.exe` |
| Gmsh Python API | 4.15.2 | import succeeded. The `gmsh` command is that environment's `gmsh.bat`. |
| CalculiX | 2.24, executable built 15 Nov 2026 | `ccx_i4_static.exe` from `calculix_2.24_4win.zip` on dhondt.de, stored outside the repository. Invocation is `ccx_i4_static.exe -i jobname`. Set `CCX` to that file. |
| OpenSeesPy | 3.8.0.0 | import succeeded |
| NumPy | 2.5.5 | import succeeded |
| SciPy | 1.18.1 | installed. The shear frequencies use the course closed form, not a SciPy call. |
| pandas | 3.1.2 | installed. This release does not need it for the checks. |
| Matplotlib | 3.11.2 | Agg backend. Course 09 writes PNG files under `project/out/`. |
| meshio | 5.3.5 | installed in the local test environment and on the CI pip line. It reads the strip VTU. |
| ParaView and pvpython | not on PATH | the GUI was not opened |
| ccx2paraview | not installed | not vendored. The writers emit VTK XML from the CalculiX tables. |
| CI | Ubuntu `calculix-ccx`, Python 3.12, pip `openseespy`, `gmsh`, and `meshio` | The job fails if `ccx` is missing. `node --test` remains. A second step runs `python -m pytest` on the Course 08, 09, and 10 test directories with `REQUIRE_SOLVERS=1`, in three processes. A missing solver is a failure rather than a skip. |

`ccx_i8.exe` from the same zip did not start (missing DLL). The static i4 executable did.

## Course 07

The Hermite panel and `bench_beam.py` stay. Lesson 14 now names three objects: the JavaScript element, the analytical Python quartic, and the Course 08 CalculiX strip. The strip is a different geometry. The analytical script still does not assemble an element.

## Course 08 strip

`python -I project/run_project.py` is unchanged when given no arguments.

`python -I project/run_project.py --all` meshes a 1 m by 0.2 m rectangle with Gmsh physical groups and solves CPS4 plane stress.

Checked on CalculiX 2.24, meshes 4 by 2 and 8 by 4:

| Quantity | Theory | Solver |
| --- | --- | --- |
| Extension | 0.0005 m | 0.0005 m |
| Height contraction | 0.00003 m | 0.00003 m |
| Left reaction | -200000 N | -200000 N |
| sigma_x | 100 MPa | 100 MPa |
| sigma_y | 0 | numerical noise below 1 Pa on the coarse mesh, and under 1 Pa on the fine mesh after averaging |

One vertical restraint removes the rigid mode. The top and bottom edges are not fixed. Output is under `project/out/`, which is gitignored.

`strip_8.vtu` carries `displacement_m` and `displacement_magnitude_m` on the points, in metres, and `stress_xx_pa`, `stress_yy_pa`, `stress_xy_pa`, and `von_mises_from_averaged_components_pa` on the cells. Each cell stress component is the mean of that element's integration points. The von Mises array is the plane-stress formula applied to those mean components. It is not the mean of the von Mises values at the integration points. Coordinates are not magnified. meshio 5.3.5 read the file. `paraview` and `pvpython` were not on PATH. The ParaView window was not opened.

`--check`, `--mesh`, `--solve`, and `--convert` do different work. `--convert` reads the existing `.dat` and does not call CalculiX.

The column deck's first factor on this 2.24 binary is 18.43138. Windows 2.22 printed 732.8435. Ubuntu 2.21 parsed a non-finite first factor. The `*BUCKLE` step contains no `*CLOAD`, so none of these is the Euler multiplier of about 1028. The 50 to 5000 screen was withdrawn rather than widened.

## Course 09

`python -I project/run_project.py --solve` builds a synthetic half-sine ground acceleration, 0.5 m/s^2 for 0.2 s. It is not a recorded earthquake.

OpenSeesPy `UniformExcitation` nodal displacement matched the equivalent force `-m a_g` and an independent Newmark integrator (`gamma = 1/2`, `beta = 1/4`) to better than 1e-8 m, with 5 percent damping. Absolute acceleration reconstructed as relative acceleration plus ground acceleration matched `(-c v - k u) / m`.

A three-storey shear building matched `uniform_shear_frequencies(3)`. The frequencies are about 14.0735, 39.4330, and 56.9823 rad/s for 1000 kg and 1e6 N/m, and the OpenSees eigenvectors follow `uniform_shear_shape` once each vector is scaled.

The same synthetic pulse drives `UniformExcitation` on that building. Each storey dashpot is `c = 2 * 0.05 * sqrt(k m)`. That 0.05 is the damping ratio of one oscillator with this k and m. It is not the modal ratio of the building. The damping matrix follows the stiffness, so the modal ratios are about 0.0223, 0.0623, and 0.0901. Each dashpot joins two nodes at the same coordinate. OpenSees does not print a `zeroLength` length warning for that pair. An independent matrix Newmark on the same `M`, `C`, and `K` matched the OpenSees relative displacement to about 3e-17 m over 0.4 s at `dt = 0.002` s. The peak relative displacement was 0.003092 m. At 0.4 s the roof was 0.001510 m with `dt = 0.002` s and 0.001499 m with `dt = 0.01` s. The difference is about 1.2e-5 m. The coarse step did not diverge. It is still not the fine-step value.

`project/out/three_storey.csv` is the OpenSees history, with units in the header. The plots use the Agg backend. They are not a reconstruction drawn from the Newmark arrays.

## Course 10

The force-density joint with supports 2 m apart, density 500 N/m, and a downward load of 200 N sits at midspan and z = -0.2 m. The residual is numerical zero. That shape is one free joint, not a cable net and not a bending shell.

`teaching_cable_net` is a 4 by 4 grid at 1 m spacing, twelve fixed boundary nodes, and four free nodes (5, 6, 9, 10). Thirty-three cables use q = 500 N/m, and each free node carries 200 N downward. The solved free coordinates are (1, 1, -0.123077), (2, 1, -0.107692), (1, 2, -0.107692), and (2, 2, -0.123077) m. The peak residual is about 6.8e-13 N. The one-way diagonals break four-fold symmetry. The CSV and SVG come from that Python solve. The form-found net is not a shell.

The S4 cantilever plate, 1 m by 0.05 m by 0.01 m, E = 200 GPa, nu = 0, tip load 10 N, displaced -0.003990 m. The beam formula is -0.004 m. Poisson ratio is 0 so the plate rigidity is the beam EI. This is a shell section, not CPS4.

Scordelis n4 on CalculiX 2.24 again placed the most negative vertical displacement within 0.005 m of -0.3024. The shell normals from the first corner of each S8R element agree in direction. Thickness is 0.25 m and E is 4.32e8 Pa. This is a static benchmark. It is not a buckling result. `scordelis_n4.vtu` stores the printed displacement. The ParaView window was not opened.

The buckling comparison is a simply supported square plate, side 1 m, thickness 0.01 m, E = 200 GPa, Poisson ratio 0.3, S8R from a Gmsh quad mesh. w = 0 on every edge, rotations free, u = 0 on the whole edge x = 0, and v = 0 at one node only. Holding v on the whole unloaded edge would restrain Poisson expansion. The reference stress is 1 MPa, applied as a consistent quadratic force inside `*BUCKLE`. The reference line load is 10000 N/m. `plate_ncr` is 723048 N/m. The deck asks for four factors because one requested factor was not always the lowest mode. The reported factor is the lowest, and the mode is the first displacement block after the factor heading. Its peak transverse component is near the centre.

| Mesh | Elements | Nodes | Lowest factor | Critical line load | Relative error |
| --- | --- | --- | --- | --- | --- |
| 8 by 8 | 64 | 225 | 71.54751 | 715475 N/m | -0.01047 |
| 12 by 12 | 144 | 481 | 71.67249 | 716725 N/m | -0.00874 |
| 16 by 16 | 256 | 833 | 71.67924 | 716792 N/m | -0.00865 |
| 24 by 24 | 576 | 1825 | 71.67884 | 716788 N/m | -0.00866 |

The absolute error falls from 8 by 8 to 16 by 16. The 24 by 24 mesh is not closer than 16 by 16. That plateau is not a convergence proof and not a physical validation. An earlier S4 probe moved away from the formula as the mesh was refined, and was not adopted. Holding only two points instead of the straight loaded edge gave a factor near 79.4 on one 8 by 8 S8R probe. A linear eigenvalue is not a collapse load.

The two-cable joint remains one joint. The 4 by 4 net remains a cable net. Neither is a shell.

## Commands

From each course directory, with the project Python on `PATH` and `CCX` set when a solve is required:

```
python -I project/run_project.py
python -I project/run_project.py --check
python -I project/run_project.py --mesh
python -I project/run_project.py --solve
python -I project/run_project.py --all
```

Course 08 separates `--check`, `--mesh`, `--solve`, and `--convert`. Course 09 uses `--check` for the closed form and `--solve` for OpenSees. Course 10 uses `--check` for the analytical set, `--solve` for the S4 plate and Scordelis, and `--all` for those runs plus the S8R plate buckling. Paths are resolved from the script file. The Node suite and the Python solver step are different CI commands. A green Node count does not replace the pytest step.

## Closeout on the same branch

This section is later than the solver notes above. Those notes stand as they were written.

The dashpot nodes were already coincident, and the length warning was already gone. The helper still built a transient analysis, and the caller then called `constraints()` again. OpenSees printed `can't set handler after analysis is created`. The helper now stops at the node, the constraint, and the element. `_transient_ready` creates the analysis once, after the masses and the load pattern. A static model uses `_static_ready` the same way. Each public function still calls `wipe()` first. Modal ratios remain about 0.022252, 0.062349, and 0.090097.

`render_pages.py` in Course 10 no longer contains a copy of `project/run_project.py`. The generator refuses to run if that file is missing or if it is not the maintained runner. A regression test runs the generator in a temporary directory and checks that the real runner's bytes do not change.

The earlier GitHub pytest line named three files: Course 08's three test modules (19), `test_portfolio.py` (9), and `test_solver_projects.py` (7). The local directories also contained `test_dynamics.py` and `test_shell.py`. The workflow now collects and runs each of the three test directories. There is no exclusion list. `REQUIRE_SOLVERS=1` fails the job when CalculiX or OpenSeesPy is missing instead of skipping those tests. On this machine, after the handler test and the generator tests were added, collection was 19, 24, and 18, and each of those runs passed with no skips.

ParaView was still not opened. A screen reader was still not used.

## Rubric

A project response needs all of these, not a single displacement:

1. Physical model and sign convention.
2. The equation that is actually solved.
3. Geometry, element type, and what was constrained.
4. The solver card and the executable version.
5. A comparison with a result that does not call that solver.
6. The file that holds the field, and the unit of each array.
7. What the number does not prove.
8. The command that regenerates it.

## What this release does not do

It does not add a lesson or a laboratory. It does not change prerequisites, colours, or progress keys. It does not open ParaView. It does not vendor ccx2paraview. It does not treat the column buckling factor as an Euler load. It does not treat the S8R plate ratio as an experiment or as proof that a finer mesh has converged. It does not claim professional competence.
