# Integrated project

Two models. Two theories. Neither one is asked to impersonate the other.

The page does not run Python. Run `python -I project/run_project.py` from the course directory. `python -I project/run_project.py --all` also builds the Gmsh strip and, when `CCX` or `ccx` is available, solves it.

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

Solver: CalculiX `*STATIC`. The checked `.dat` on CalculiX 2.24 matched those values on a 4 by 2 mesh and an 8 by 4 mesh. The script writes `project/out/strip_8.vtu` with the nodal displacement in metres. ParaView was not installed here, so the VTU was checked as a file rather than opened in the ParaView window. The drawing scale is 1. A magnified view would not be the physical displacement.

This strip is not the 6 m beam from Course 07.

## Part B. Euler portal

Question: what is the drift, and do the horizontal reactions balance 10 kN?

Idealisation: Euler-Bernoulli frame, small displacement. OpenSees `elasticBeamColumn` with `geomTransf Linear` is the solver element asked to match it. CalculiX B31 is not this model.

Geometry: 3 m high, 4 m wide, fixed bases, 50 mm by 200 mm section, 10 kN at the left eaves.

Verification: base shear -10 kN on the frame, and the teaching drift from `frame_drift_m`. An OpenSees number is printed only when the library imports.

Limitation: no geometric stiffness, no mass in the static model, no recorded ground motion, no code check.

## What you submit

The question, the idealisation, the file path, the log or the absence message, the comparison, and the limitations. A browser mark under `academy-course-08` is not this submission.
