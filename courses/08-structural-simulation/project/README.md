# Integrated project

Two models. Two theories. Neither one is asked to impersonate the other.

The page does not run Python. From any working directory:

```
python -I path/to/project/run_project.py
python -I path/to/project/run_project.py --check
python -I path/to/project/run_project.py --mesh
python -I path/to/project/run_project.py --solve
python -I path/to/project/run_project.py --convert
python -I path/to/project/run_project.py --all
```

`--check` prints the analytical strip and whether Gmsh and CalculiX can be found. It does not mesh. `--mesh` writes `project/out/strip_8.msh`, `strip_8.inp`, and `strip_8.json`. `--solve` runs CalculiX on that input and stops if the input is missing. `--convert` writes `strip_8.vtu` from the existing `.dat` and does not run CalculiX. `--all` is those three steps in order. Generated files stay in `project/out/`, which is gitignored.

On this Windows machine the checked executable is `ccx_i4_static.exe` from the CalculiX 2.24 bundle, stored outside the repository. PowerShell:

```
$env:Path = "C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test\Scripts;" + $env:Path
$env:CCX = "C:\Users\ASUS\Research\studio-structural-simulation\ccx-win\extracted\calculix_2.24_4win\ccx_i4_static.exe"
```

`CCX` may be a full path, including a path that contains spaces. The runner passes that path as one argument. Names also recognised on `PATH` are `ccx`, `ccx.exe`, `ccx_i4_static.exe`, `ccx_static.exe`, and `ccx_dynamic.exe`. Ubuntu `calculix-ccx` provides `ccx`. `ccx_i8.exe` from the same zip did not start. Do not install the solver into the repository.

## Part A. CalculiX plane-stress patch

Question: does the patch recover 80 MPa and the axial extension of the bar?

Idealisation: linear isotropic plane stress, CPS3, not a shell.

Geometry and mesh: `calculix/patch_cps3.inp`, a 2 m by 0.2 m rectangle, thickness 0.0025 m, two triangles.

Material: E = 200 GPa, nu = 0.3.

Supports: the left edge is fixed in x, and one node is fixed in y so the patch can contract.

Loads: 20 kN in x on each right-hand node.

Solver: `*STATIC`. Read `.dat`.

Verification: analytical stress 80 MPa, tip 0.0008 m, lateral displacement -2.4e-5 m when nu is 0.3.

Limitation: this is not a shell, not a plate design, and not a test of a specimen.

## Part C. Gmsh tension strip

Question: does a uniform 100 MPa traction on a 1 m by 0.2 m by 0.01 m strip recover the bar extension and the Poisson contraction?

Idealisation: CPS4 plane stress. Physical groups `domain`, `left`, `right`, `bottom`, and `top` are defined before meshing. `Mesh.SaveAll` stays off, so the groups have to be present or Gmsh would drop the ungrouped mesh.

Supports: every left node has u_x = 0. One bottom-left node has u_y = 0. The top and bottom edges carry no traction.

Reference, derived before the solver: axial strain 0.0005, extension 0.0005 m, height contraction 0.00003 m, resultant 200000 N, sigma_x = 100 MPa, sigma_y = 0.

Solver: CalculiX `*STATIC`. The checked `.dat` on CalculiX 2.24 matched those values on a 4 by 2 mesh and an 8 by 4 mesh.

`strip_8.vtu` is ASCII VTK XML. Point data: `displacement_m` (three components, metres) and `displacement_magnitude_m`. Cell data: `stress_xx_pa`, `stress_yy_pa`, `stress_xy_pa`, and `von_mises_from_averaged_components_pa`. Each stress component is the mean of that element's integration-point stresses. The von Mises array applies the plane-stress formula to those mean components. It is not the mean of the von Mises values at the integration points. No value is copied onto a neighbour, and the point coordinates are not magnified.

To open the file in ParaView: File, Open, choose `project/out/strip_8.vtu`, Apply, and colour by `displacement_magnitude_m` or by `von_mises_from_averaged_components_pa`. `paraview` and `pvpython` were not on PATH here. The ParaView window was not opened. meshio 5.3.5 read the arrays.

Troubleshooting: if `--solve` says the input is missing, run `--mesh`. If `--convert` says the table is missing, run `--solve`. If CalculiX is missing, the message names `ccx` and no displacement is invented.

This strip is not the 6 m beam from Course 07.

## Part B. Euler portal

Question: what is the drift, and do the horizontal reactions balance 10 kN?

Idealisation: Euler-Bernoulli frame, small displacement. OpenSees `elasticBeamColumn` with `geomTransf Linear` is the solver element asked to match it. CalculiX B31 is not this model.

Geometry: 3 m high, 4 m wide, fixed bases, 50 mm by 200 mm section, 10 kN at the left eaves.

Verification: base shear -10 kN on the frame, and the teaching drift from `frame_drift_m`. An OpenSees number is printed only when the library imports.

Limitation: no geometric stiffness, no mass in the static model, no recorded ground motion, no code check.

## What you submit

The question, the idealisation, the file path, the log or the absence message, the comparison, and the limitations. A browser mark under `academy-course-08` is not this submission.
