# Integrated project

Two models. Two theories. Neither one is asked to impersonate the other.

The page does not run Python. Run `python -I project/run_project.py` from the course directory.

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

## Part B. Euler portal

Question: what is the drift, and do the horizontal reactions balance 10 kN?

Idealisation: Euler-Bernoulli frame, small displacement. OpenSees `elasticBeamColumn` with `geomTransf Linear` is the solver element asked to match it. CalculiX B31 is not this model.

Geometry: 3 m high, 4 m wide, fixed bases, 50 mm by 200 mm section, 10 kN at the left eaves.

Verification: base shear -10 kN on the frame, and the teaching drift from `frame_drift_m`. An OpenSees number is printed only when the library imports.

Limitation: no geometric stiffness, no mass in the static model, no recorded ground motion, no code check.

## What you submit

The question, the idealisation, the file path, the log or the absence message, the comparison, and the limitations. A browser mark under `academy-course-08` is not this submission.
