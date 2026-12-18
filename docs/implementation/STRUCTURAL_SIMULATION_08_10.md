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
| Matplotlib | 3.11.2 | installed. The checked figures are VTU text and CalculiX `.dat` tables. |
| ParaView and pvpython | not on PATH | not run |
| ccx2paraview | not installed | not vendored. The strip writer emits VTK XML directly from the `.dat` displacements. |
| CI | Ubuntu `calculix-ccx`, plus pip `openseespy` and `gmsh` | GitHub Actions already installed CalculiX. Gmsh was added to that install line. |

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

One vertical restraint removes the rigid mode. The top and bottom edges are not fixed. Output is under `project/out/`, which is gitignored. `strip_8.vtu` carries `displacement_m` with three components. ParaView was not opened.

The older `column_buckle.inp` factor on this 2.24 binary was about 18.4, outside the 50 to 5000 band recorded for the 2.22 build. That deck is still not an Euler load. The assertion was not widened.

## Course 09

`python -I project/run_project.py --solve` builds a synthetic half-sine ground acceleration, 0.5 m/s^2 for 0.2 s. It is not a recorded earthquake.

OpenSeesPy `UniformExcitation` nodal displacement matched the equivalent force `-m a_g` and an independent Newmark integrator (`gamma = 1/2`, `beta = 1/4`) to better than 1e-8 m, with 5 percent damping. Absolute acceleration reconstructed as relative acceleration plus ground acceleration matched `(-c v - k u) / m`.

A three-storey shear building matched `uniform_shear_frequencies(3)` to about 1e-14 rad/s. The frequencies are about 14.073, 39.433, and 56.982 rad/s for 1000 kg and 1e6 N/m. A step of 0.01 s does not reproduce the 0.002 s history. Unconditional stability of average acceleration is not accuracy at an arbitrary step.

## Course 10

The force-density joint with supports 2 m apart, density 500 N/m, and a downward load of 200 N sits at midspan and z = -0.2 m. The residual is numerical zero. That shape is a cable joint, not a bending shell.

The S4 cantilever plate, 1 m by 0.05 m by 0.01 m, E = 200 GPa, nu = 0, tip load 10 N, displaced -0.003990 m. The beam formula is -0.004 m. Poisson ratio is 0 so the plate rigidity is the beam EI. This is a shell section, not CPS4.

Scordelis n4 on CalculiX 2.24 gave a most negative vertical displacement of -0.30325 m, against the course target 0.3024. The same pair, 0.29802 and 0.30325, was already recorded for a 2.23 run. This rerun confirms it. It is a numerical benchmark, not an experiment. Linear eigenvalue buckling of the old column deck was not adopted as a new result.

## Commands

From each course directory, with the project Python on `PATH` and `CCX` set when a solve is required:

```
python -I project/run_project.py
python -I project/run_project.py --check
python -I project/run_project.py --mesh
python -I project/run_project.py --solve
python -I project/run_project.py --all
```

Course 09 has no separate mesh command. `--check` and `--solve` run the OpenSees comparison. Paths are resolved from the script file, so the shell's current directory does not have to be the script directory if you pass the script path.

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

It does not add a lesson or a laboratory. It does not change prerequisites, colours, or progress keys. It does not open ParaView. It does not vendor ccx2paraview. It does not treat the column buckling factor as an Euler load. It does not claim a physical experiment or professional competence.
