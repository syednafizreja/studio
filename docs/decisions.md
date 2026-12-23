# Decisions

Educational text in this file is CC BY 4.0, Syed Nafiz Reja Hasib.

## 2026-12-02 — The site root is the Academy

The root page is the Academy home. The forty-room lesson stays at `studio.html`, with the same scripts, the same progress key, and the same hash routes. A room hash on the root, such as `#/push`, redirects to `studio.html` with that hash and the same query string. The lesson engine was not rewritten.

The home states the purpose of the programme and the boundary of what is open. Programming, mechanics beyond the pictures, finite elements, and the portfolio studies are named as not open. They are not links. The home uses the existing colour tokens. Its title is the one size larger than a room title.

## 2026-12-02 — Course 01 is a taught course beside Studio

Studio stays the forty-room laboratory at `studio.html`. The lesson engine was not changed. Course 01 lives under `courses/01-engineering-foundations/` and is linked from pathway 01. The other eleven pathways stay planned.

The shared calculation is `js/foundations.js`, with a Python twin in `python/foundations.py`. The same cable formulas are used by the tests, the vector laboratory, and the downloadable programs. The site calculates in JavaScript. Python runs on the learner's machine. The page does not claim that Python runs in the browser.

Angles are measured from the positive x axis, anticlockwise, in degrees. Positive x is to the right and positive y is up, matching Studio. A rise above the negative horizontal is 180 degrees minus that rise. The worked joint is 10 kN down, 30 degrees above the negative horizontal, and 45 degrees above the positive horizontal. The mini project is 8 kN down, 40 degrees above the negative horizontal, and 60 degrees above the positive horizontal. Those numbers come from `twoCableJoint`. A zero residual checks the model. It is not a safety proof. The laboratory is a particle teaching model, not a building analysis.

Progress for the course is `academy-course-01` in this browser. It is not `studio-arrows-cleared`, and it is not a certificate.

## 2026-12-02 — Course 02 teaches the prismatic bar, not the cable joints

Course 02 lives under `courses/02-python-engineering/` and is linked from pathway 02. Pathways 03 to 12 stay planned. Studio and Course 01 stay where they were. The shared cable module `js/foundations.js` and `python/foundations.py` was not changed.

The Course 02 model is a prismatic axial bar written for class. T1 is 2.4 m, 20 mm by 40 mm, 25 kN, and 200 GPa, which gives 800 mm2, 31.25 MPa, and 0.375 mm. Those values come from `python/barbench.py` and the JavaScript twin `js/barbench.js`. The page calculates checks in JavaScript. Python runs on the learner's machine. The laboratories say they do not run Python.

Course 01 keeps two cable joints apart. Lesson 04 is 10 kN down, 150 degrees and 45 degrees, about 7.321 kN and 8.966 kN. Lesson 08 is 8 kN down, 140 degrees and 60 degrees, and the lesson page still withholds 4.062 kN and 6.223 kN. Course 02 does not solve either joint.

The classroom CSV is invented. Empty cells stay empty. A negative width is rejected. A passing pytest run checks the implementation against the hand values. It does not validate the bar as a physical member. Progress is `academy-course-02`. It is not a certificate.

The site test installs Python 3.12 and this course's requirements before `node --test`, because lessons 07 to 13 import NumPy, SciPy, Matplotlib, pandas, and pytest. `python/barbench.py` itself stays on the standard library so `python -I` can still check T1.

## 2026-12-02 — Course 03 teaches one pedagogical oscillator

Course 03 lives under `courses/03-calculus-differential-equations/` and is the third taught course, opened from pathway 01. Pathways 03 to 12 stay planned. Studio, Course 01, and Course 02 stay where they were. Progress is `academy-course-03` in this browser. It is not a certificate and it is not `studio-arrows-cleared`.

The shared calculation is `python/maths.py`, with a JavaScript twin in `js/maths.js`. The page calculates in JavaScript. Python runs on the learner's machine. The pages say they do not run Python. The pictures are SVG graphs of scalar functions. Three.js is not used, because these quantities are not a spatial scene.

The classroom oscillator is a teaching model, not a building and not a portfolio study. Mass is 2 kg, stiffness is 200 N/m, damping is 4 N s/m, and the release is 0.02 m from rest. The undamped natural frequency is 10 rad/s and the damping ratio is 0.1. Tolerances live in `tests/test_maths.py`. A function returning a number is not, by itself, a correct integral or a correct time step. SciPy is introduced only after Euler and Runge-Kutta are written by hand.

## 2026-12-02 — Course 04 teaches a spring chain, not a finite-element code

Course 04 lives under `courses/04-linear-algebra-numerical-methods/` and is the fourth taught course, opened from pathway 01. Pathways 03 to 12 stay planned. Studio and Courses 01, 02, and 03 stay where they were. Progress is `academy-course-04` in this browser. It is not a certificate and it is not `studio-arrows-cleared`.

The shared calculation is `python/linalg.py`, with a JavaScript twin in `js/linalg.js`. The page calculates in JavaScript. Python runs on the learner's machine. The pages say they do not run Python. The pictures are SVG. Three.js is not used, because a matrix and a one-dimensional chain are not a spatial scene.

The classroom model is two or three axial springs of 100 N/m, a fixed left node, and 10 N at the free end. The two-spring displacements are 0.1 m and 0.2 m, the support is -10 N, and the stored energy is 1 J. A simply supported beam of span 6 m with 12 kN placed 2 m from the left has reactions 8 kN and 4 kN. These are teaching numbers. They are not a building, not a frame, and not a reproduction of the diaphragm, shell, rib, diagrid, NiTi, or pavement studies. Tolerances live in `tests/test_linalg.py`. A passing test does not validate the physical model. SciPy is introduced only after elimination, LU, and the hand eigenpairs.

## 2026-12-02 — Course 05 teaches determinate statics, not a building

Course 05 lives under `courses/05-statics-structural-mechanics/` and is the fifth taught course. It opens pathway 04. Pathways 03 and 05 to 12 stay planned. Studio and Courses 01 to 04 stay where they were. Progress is `academy-course-05` in this browser. It is not a certificate and it is not `studio-arrows-cleared`.

The shared calculation is `python/statics.py`, with a JavaScript twin in `js/statics.js`. The page calculates in JavaScript. Python runs on the learner's machine. The pages say they do not run Python. The pictures are SVG. Three.js is not used.

The classroom beam is the Course 04 span: 6 m, 12 kN downward at 2 m, reactions 8 kN and 4 kN. Shear is 8 kN then -4 kN. The sagging moment peaks at 16 kN m. Positive moment compresses the top. Positive shear is upward on the left face. With downward displacement positive, the curvature used here is EI v'' = -M. The rectangle is 50 mm by 200 mm, so I is 1/30000 m^4, the outer bending stress is 48 MPa, the peak shear stress is 1.2 MPa, and the displacement under the load is 6.4 mm. E is 200 GPa.

The truss spans 6 m, rises 4 m, and carries 12 kN at the apex. The rafters are at 7.5 kN compression and the chord at 4.5 kN tension, tension positive. The bracket tie is at 20 kN tension and the boom at 16 kN compression. The separate axial bar is 40 kN, 500 mm^2, 2 m, 80 MPa, and 0.8 mm. It is not Course 02's bar.

A fixed-fixed beam is left unsolved: degree 2 in bending if axial behaviour is set aside, degree 3 in the full planar count. These are teaching numbers. They are not a code check and not a reproduction of the diaphragm, shell, rib, diagrid, NiTi, or pavement studies. Tolerances live in `tests/test_statics.py`. A passing test does not validate the physical model. NumPy is introduced only after the hand reactions.

## 2026-12-02 - Course 05 covers the statics syllabus, and pathway 04 stays partly open

Course 05 now includes torsion of a circular shaft, Poisson and temperature as separate axial effects, section modulus, both statements of the elastic curve, a cantilever tip, strain energy and a truss virtual-work displacement, combined axial and bending stress, ideal Euler buckling, zero-force members, a contraflexure beam, and a small equilibrium matrix. These are teaching calculations. They are not a code check and not a finite-element formulation.

Pathway 04 on the homepage is partly open. Course 05 is the open statics module. Course 04 remains an open mathematics course and does not finish that path. Pathways 01 and 02 stay open to begin. Pathways 03 and 05 to 12 stay planned. A zero equilibrium residual is arithmetic. It is not evidence that a member is safe. SciPy is used only to integrate the known curvature and compare it with the closed-form 6.4 mm. The lesson engine was not edited.

## 2026-12-03 - Course 06 teaches educational geometry, and pathway 03 stays partly open

Course 06 lives under `courses/06-computational-geometry/` and is the sixth taught course. It opens pathway 03. Force-density form-finding is not open, so the pathway stays partial. Pathways 01 and 02 stay open to begin. Pathway 04 stays partly open. Pathways 05 to 12 stay planned. Finite elements stay closed. Studio and Courses 01 to 05 stay where they were. Progress is `academy-course-06` in this browser. It is not a certificate and it is not `studio-arrows-cleared`.

The shared calculation is `python/geometry.py`, with a JavaScript twin in `js/geometry.js`. The page calculates in JavaScript. Python runs on the learner's machine. The pages say they do not run Python. The solid views use the vendored three.js. Each laboratory also draws a two-dimensional figure from the same functions, so a missing WebGL context still shows the calculation.

The classroom member runs from (0, 0, 0) m to (6, 4, 0) m. Its length is sqrt(52) m. The circular arch of span 8 m and rise 2 m has radius 5 m. The educational shell is y = 1.2 (1 - (x/4)^2) (1 - (z/3)^2) metres, y upward. At the crown, k1 = -0.15 per metre and k2 = -4/15 per metre, with H = (k1 + k2) / 2. The coarse surface mesh has 20 nodes and 24 triangles. The chord gap on a 2 m step is 0.075 m. These are teaching numbers. They are not ShellForm, not a building, and not a finite-element result. Tolerances live in `tests/test_geometry.py`. A passing test does not validate the physical model. FreeCAD, Rhino, and Grasshopper are described and were not executed in this repository.

## 2026-12-03 - The shell project writes a mesh package, and Gmsh is checked by height

`project/shell_study.py` now writes `geometry_report.json`, `shell-coarse.msh`, and `shell-fine.msh` from `parameters.json`. The report records the equation, the crown, the Bezier centre (0, 4.8, 0) m, both meshes, and face quality. Coarse plan Jacobians are 4 m^2 and the largest edge aspect ratio is 1.511. Fine plan Jacobians are 1 m^2 and the largest aspect ratio is 1.563, so the closer chord is not a better-shaped triangle. The files have no material, load, or support.

The same graph is an exact degree-2 Bezier patch. `exercises/gmsh_shell.py` sends those nine controls to Gmsh and requires the meshed nodes to lie within 1e-8 m of the equation. The Gmsh node count is not locked. If Gmsh is missing, or if its wheel cannot load a system library such as libGLU, the script says so and does not invent a count. The committed meshes come from the course writer. `gmsh` is listed in the course requirements. The Ubuntu test image also installs `libglu1-mesa`, because the Linux wheel needs that library. The height check was run here with Gmsh 4.15.2.

## 2026-12-03 - Course 07 teaches a first finite element solver, and pathway 05 stays partly open

Course 07 lives under `courses/07-finite-element-methods/` and is the seventh taught course. It opens pathway 05. Plates, shells, geometric nonlinearity, and dynamics are not open, so the pathway stays partial. Pathways 01 and 02 stay open to begin. Pathways 03 and 04 stay partly open. Pathways 06 to 12 stay planned. Studio and Courses 01 to 06 stay where they were. Progress is `academy-course-07` in this browser. It is not a certificate and it is not `studio-arrows-cleared`.

The shared calculation is `python/fem.py`, with a JavaScript twin in `js/fem.js`. The page calculates in JavaScript. Python runs on the learner's machine. The pages say they do not run Python. The figures are SVG. The lesson engine was not edited.

The classroom bar is the Course 05 bar: E is 200 GPa, A is 500 mm^2, L is 2 m, and N is 40 kN. Two equal elements give the closed-form tip of 0.8 mm, a stress of 80 MPa, and a support force of 40 kN opposite the pull. The classroom beam is the Course 05 beam: span 6 m, 12 kN down at 2 m, reactions 8 kN and 4 kN, moment 16 kN m, and a downward displacement of 6.4 mm. One element on the whole span keeps those reactions and misses the moment and the displacement, because the cubic cannot represent the kink in moment. A support under the load makes the tip displacement zero while equilibrium still holds. Refinement that keeps a node on that support does not repair the model. These are teaching numbers. They are not a code check, not CalculiX, not OpenSees, and not an analysis of the Course 06 shell. Tolerances live in `tests/test_fem.py`. A passing test does not validate the physical model.

## 2026-12-03 - Course 07 adds a truss and a plane-stress triangle

The same course now teaches the strong form, the weak form, a pin-jointed truss, and a constant-strain triangle in plane stress, beside the bar and the Euler-Bernoulli beam. The package is `python/academy_fem`. `python/fem.py` only re-exports the snapshot. The JavaScript twin remains `js/fem.js`. Pages still do not run Python. The figures stay SVG.

The king-post truss matches the Course 05 joint forces: rafters of 7.5 kN compression, chord of 4.5 kN tension, reactions of 6 kN, and an apex movement of 0.57 mm. The plane-stress patch on a strip with the bar area recovers 80 MPa. A plane-stress cantilever, refined from 2 to 8 columns, moves from about 0.179 mm to about 1.443 mm and stays well below the beam tip of 4.8 mm. That gap is model form as well as mesh. Gmsh is optional. A failed import prints one sentence and does not invent a node count. The triangle is not a shell and not a brick. No Timoshenko element is claimed. No spring is added to a singular model.

Pathway 05 stays partial. Plates, shells, geometric nonlinearity, and dynamics are not open. Pathways 01 and 02 stay open to begin. Pathways 03 and 04 stay partly open. Pathways 06 to 12 stay planned. The solver is educational. It is not CalculiX and not OpenSeesPy. Progress remains `academy-course-07`. It is not a certificate.

## 2026-12-03 - Course 07 checks the same matrix with NumPy and SciPy

Element stiffness is still written out in `python/academy_fem/elements`. NumPy and SciPy only solve or measure a matrix the package has already formed. A sparse LU must agree with the teaching elimination on the reduced bar, and a singular matrix must still be refused with no added spring. Inputs for the classroom problems live in `data/`. Tolerances are explained in `courses/07-finite-element-methods/tests/TOLERANCES.md`. Gmsh remains optional. A skipped import is not a mesh. The question bank is `questions.html`. Pages still do not run Python.

## 2026-12-03 - Course 08 teaches elementary CalculiX and OpenSeesPy models, and pathway 05 stays partly open

Course 08 lives under `courses/08-structural-simulation/`. It is the eighth taught course. Progress is `academy-course-08` in this browser. It is not a certificate and it is not `studio-arrows-cleared`. Pathway 05 stays partial. Pathways 01 and 02 stay open to begin. Pathways 03 and 04 stay partly open. Pathways 06 to 12 stay planned. A teaching transient does not open the seismic pathway.

The educational calculations are `python/academy_sim`, with a JavaScript twin in `js/sim.js`. Pages calculate in JavaScript. They do not run Python, CalculiX, or OpenSeesPy. CalculiX decks live in `calculix/`. OpenSeesPy models live in `python/solvers/opensees_models.py` and run only when that package imports. A missing program is reported. Its result is not invented.

The two packages are not forced onto one formulation. The browser bar, truss, Euler beam, and portal use the teaching functions. CalculiX `T3D2`, `CPS3`, and `B31` are separate decks. `CPS3` is plane stress and is not `S4`. An eigenvalue factor is not a nonlinear buckling capacity. `Steel01` is not the NiTi return map. The transient is a teaching half-sine, not a ground-motion record.

A Windows CalculiX 2.22 `ccx_static` run, built 4 August 2024, is recorded in `verification/MATRIX.md` as that run. The automated test does not lock the B31 factor or the shell displacement to that build. Ubuntu `calculix-ccx` is 2.17 on 22.04 and 2.21 on 24.04 and 26.04. The executable is `ccx`. The official Windows zip contains `ccx_static.exe` and `ccx_dynamic.exe`, not `ccx.exe`. A skip is not a solver pass. Verification is not experimental validation. No specimen was tested.

## 2026-12-03 - Course 08 states a seven-part viva and a cross-build CalculiX check

Workflow 47122693644 failed on d50956e. Ubuntu calculix-ccx 2.21 parsed a non-finite first factor for column_buckle.inp and did not print the Windows phrase for singular.inp. Both processes returned status 0. A finite factor must lie between 50 and 5000. A non-finite factor is not used as a load. The singular check is status 0 and an empty displacement table. The Windows phrase stays a record of the 2.22 run.

Each viva note now states the examiner's intention, the prerequisites, a technically sound model answer, the mathematical or software explanation, a common weak answer, a follow-up, and the expected defence. applications.html separates the classroom models from the studies named on the Academy homepage. It does not rerun those repositories. Pathways 06 to 12 stay planned.

A later local Windows run of CalculiX 2.22 ccx_static again printed the first factor 0.7328435E+03 and an empty singular.dat. OpenSeesPy 3.8.0.0 passed in the course virtual environment. node --test was 115 pass. That local pass is not the GitHub run.

## 2026-12-03 - Course 09 teaches structural dynamics, and pathway 07 opens only in part

Course 09 lives under `courses/09-structural-dynamics/`. It is the ninth taught course. Progress is `academy-course-09` in this browser. It is not a certificate and it is not `studio-arrows-cleared`. Pathway 07 is partial. Pathways 01 and 02 stay open to begin. Pathways 03, 04, and 05 stay partly open. Pathways 06, 08, 09, 10, 11, and 12 stay planned. A shell design and a nonlinear shell proof stay closed.

The educational calculations are `python/academy_dyn`, with a JavaScript twin in `js/dynamics.js`. Pages calculate in JavaScript. They do not run Python or OpenSeesPy. The ground motion shipped with the course is the synthetic file `data/synthetic_modulated.csv`. Its checksum is in `data/PROVENANCE.md`. It is not a recorded earthquake, and scaling its peak to 1 m/s^2 is not spectrum matching. The half-sine file is a debug pulse. Recorded waveforms are not copied into the repository.

The two-storey shear check is 2 mm and 3 mm. Mode 1 alone sits about 0.065 mm above that roof for equal static forces, and both modes recover 3 mm. The flexible diaphragm is 1.12 mm and 3.52 mm. The rigid value is 1.60 mm. An elastic-perfectly plastic demand of 8000 N is refused: the unbalanced force is 3000 N and no displacement is stored. Rayleigh damping is 0.05 at the two anchor frequencies and lower at the geometric mean. Average acceleration is gamma 1/2 and beta 1/4. Unconditional stability is stated for linear problems only.

The synthetic CSV checksum is the published file. A later Linux run of the same expression can differ in the last digits of sine and exp, so the exercise compares accelerations within 1e-9 m/s^2 instead of requiring identical bytes. That tolerance is not a licence to relabel the file as a record.

OpenSees comparison uses the unit truss and the shear stack when `openseespy` imports. A frame with free joint rotation is a different idealisation and is not forced onto the shear frequencies. A missing import is reported. A failed analysis is not replaced with a displacement. This course does not rerun the 605-analysis diaphragm matrix, the diagrid search, or a NiTi return map. The bilinear spring is not that return map and not the OpenSees SelfCentering fuse. Shell vibration is not shell buckling, and this course does not analyse a shell. No experiment is claimed, and no design-code check is claimed.

## 2026-12-04 - Course 10 teaches shell mechanics, and three pathways stay only partly open

Course 10 lives under `courses/10-shell-mechanics/`. It is the tenth taught course. Progress is `academy-course-10` in this browser. It is not a certificate and it is not `studio-arrows-cleared`. Pathways 01 and 02 stay open to begin. Pathways 03, 04, and 05 stay partly open because the course adds an educational force-density network and an educational shell model. Pathway 07 stays partly open. Pathways 06, 08, 09, 10, 11, and 12 stay planned. A design-code shell is not open. The whole shell-mechanics specialisation is not finished.

The educational calculations are `python/academy_shell`, with a JavaScript twin in `js/shell.js`. Positive force density is tension. The tripod solves at (1, 2/3, 1) m. The cable left node sits at z = -0.5 m. The stress-free two-bar arch of rise 0.2 m peaks above the stress-free arch of rise 0.18 m. Pages calculate in JavaScript. They do not run Python or CalculiX.

The CalculiX checks, when `ccx` is present, are an S8R cantilever strip and the Scordelis roof on this course's own decks. A missing executable is a skip, not a number. The short-cylinder displacement probe did not match membrane theory and is not quoted as a check. Plate and strip eigenvalue probes did not recover the classical loads and are not shipped. No Riks deck is shipped. This course does not claim a new shell element.

ShellForm was read at 063352b, ShellBench at e3a724f, and the ribs checkout at d2f850e. Those repositories were not modified and their campaigns were not rerun. The ribs form-finding import is ShellBench, not ShellForm. The Zoelly pressure and the long-cylinder axial stress are teaching formulas from secondary sources and are marked for the author to confirm. The Scordelis target 0.3024 is the ShellBench CSV transcription of MacNeal and Harder. The journal PDF was not opened. Agreement with 0.3024 is verification against a numerical target, not an experiment.

## 2026-12-04 - Course 11 teaches constitutive models, and pathway 06 opens only in part

Course 11 lives under `courses/11-computational-materials/`. It is the eleventh taught course. Progress is `academy-course-11` in this browser. It is not a certificate and it is not `studio-arrows-cleared`. Pathways 01 and 02 stay open to begin. Pathways 03, 04, 05, and 07 stay partly open. Pathway 06 is partly open because this course publishes an educational return map and an educational flag reading. The materials specialisation is not finished. Pathways 08, 09, 10, 11, and 12 stay planned.

The educational calculations are `python/academy_materials`, with a JavaScript twin in `js/materials.js`. Pages calculate in JavaScript. They do not run Python, OpenSees, or CalculiX. The package does not import the diagrid repository.

Two material pathways stay separate. Pathway A is the OpenSees SelfCentering or Steel02 fuse. The initial reverse stress is 110 MPa and the gap is 270 MPa. Pathway B is the signed-martensite return map. For the copied default parameters the educational flag and the return map agree to roundoff at strains at or below the bearing strain 0.071. At strain 0.072 the stresses differ by 9.7165991902836 MPa. The frame builder does not call `niti_update`.

The tangent relative error on the four metadata states is 1.8504164817172542e-10. One jump from strain 0 to 0.02 dissipates -0.5611336032388654 MJ/m^3. The NumPy 5001-point minimum is -1.700029006457271e-15 MJ/m^3. The stored identification summary was transcribed and not rerun. Two recovered parameters and three true parameters lie outside the reported percentile intervals. Those intervals are not calibrated coverage. PyTorch was not added. No coupon is in the course. The model is educational. It is not a validated material law. Drift and carbon figures, where quoted, are attributed to the research table and were not recomputed.

## 2026-12-04 - Course 14 teaches a reproducible beam experiment, and pathway 10 opens only in part

Course 14 lives under `courses/14-research-software-reproducibility/`. It is the fourteenth taught course. Progress is `academy-course-14` in this browser. It is not a certificate and it is not `studio-arrows-cleared`. Pathway 10 is partly open. Pathways 11 and 12 stay planned. Pathway 09 stays partly open. Completing the course does not make a later study reproducible and does not make the learner a professional software engineer.

The teaching model is a simply supported Euler-Bernoulli beam, span 8 m, uniform load 12000 N/m, modulus 2.1e11 Pa, second moment 0.0002 m^4, depth 0.3 m. Self-weight and shear deformation are omitted. An independent fraction check gives reactions of 48000 N, a midspan moment of 96000 N m, a stress of 72 MPa, and a downward deflection of 8/525 m. The package is `academy_repro`. It imports the standard library only. The browser laboratories calculate in JavaScript and do not run pytest, Git, Docker, or GitHub Actions.

`python -m pytest -q` reported 12 passed. Two temporary runs wrote identical `results.json`, `samples.csv`, and `REPORT.md`. Their manifest clocks differed. The experiment identifier of that configuration was `5881fd0e278626789ac1b56d9a2b39a77ccfea3dce3d3735acec3378695c26f0`. A hash identifies bytes. It does not validate the beam. No measurement is in the course.

## 2026-12-04 - Course 14 audit corrected input checks, provenance, and narrow pages

The commit `3bb96231e1c979ee0da2a43f5f2f403fa11455f8` was left in history. This note records the follow-up.

`config.validate` accepted `14.9` as the seed 14, because `int()` truncates. The seed and the sample count now have to be real integers. A Boolean is refused.

The experiment read `git status` after writing its output directory. A clean tree that wrote `project/run` recorded `worktree_dirty: true`, so the instruction to rebuild that directory for a clean manifest could not succeed. The status is read before the writes. A later `git status` can still list the generated files. The manifest still does not store those file names. A revision that cannot be read is `unavailable` with a null flag. A status failure after a valid revision keeps the revision and stores a null flag.

The manifest command always said `--outdir project/run`, even when the directory was elsewhere. A path outside the working directory is recorded by its name only, so an absolute home path is not stored. A call that is not the command-line program records `academy_repro.experiment.execute`.

The generated report told a reader to put the package on `PYTHONPATH`, and it said `project/run_project.py` called the command-line program. `python -I` ignores `PYTHONPATH`. `python/run_cli.py` inserts its own directory. `project/run_project.py` calls the experiment function into a temporary directory.

Five lesson pages overflowed a 390 px wide viewport because a long address or the SHA-256 digest of `abc` could not break. The course stylesheet now allows those tokens to break. Courses 01 to 13 were not restyled.

On Python 3.15.0, `python -m pytest -q` in the course directory reported 18 passed. The closed form remains 8/525 m. The 800-panel integral is not bitwise equal to it. The same configuration identifier is `5881fd0e278626789ac1b56d9a2b39a77ccfea3dce3d3735acec3378695c26f0`. A matching hash still does not validate the beam.

`node --test` on this machine, with `python` at 3.15.0, reported 155 passed and 2 failed out of 157. Both failures are `test/course12.test.js` importing pymoo. The same two tests fail on the parent commit `e5e588b9bc6d59cbb6bd3ad074068c1ada5aff36`. PyPI lists a Windows wheel of pymoo 0.6.1.5 and of pymoo 0.6.2 for Python 3.12, and no Python 3.15 wheel. The GitHub workflow already selects Python 3.12. Course 12's scientific code was not changed to hide the local failure. A local Python 3.12.15 virtual environment resolved `pymoo-0.6.2-cp312-cp312-win_amd64.whl` and then stalled while downloading SciPy, so the Course 12 tests were not re-run under 3.12 on this machine. The workflow itself was not executed, because these commits were not pushed.

## 2026-12-04 - Phase 1 two-surface tokens, without a second typeface

Academy reading pages (the homepage, course indexes, lessons, assessments) use a light editorial surface. Laboratories, pages with `data-lab`, and `studio.html` keep the dark computational surface. Both share Geist, the 40 rem measure, 2 px cyan focus rings, and the existing control height.

Proposed editorial accent `#0e7490` is 4.31:1 on the secondary panel `#ebe6dc`. The live accent is `#0b5f76`, which is 5.80:1 on that panel and 4.80:1 on the border `#d9d2c5`. Studio hint `#6b6a66` was 3.59:1 on `#0d0d0e`. The laboratory faint token is `#84837f` (5.12:1), still below muted `#8d8c88` (5.77:1). Skip-link ink and background are `#f4f1ea` on `#1c1915` (15.52:1) and are locked above `body.course a`.

Existing SVG figures use `#ecebe8` fills. Figure wells, code blocks, and homepage plates stay on the laboratory stage `#09090a` so those drawings remain readable. Equations stay selectable text. Course 14's index now boots the same `data-lesson="index"` learning shell as Course 13. The homepage footer lists Courses 01-14 from `COURSES` in `src/learn/map.js`. Pathways 11 and 12 stay unlinked. Progress keys were not renamed. `src/app.js`, `src/stage.js`, `src/rooms.js`, and `src/balance.js` were not edited.

## 2026-12-04 - The homepage is a front door, and the catalogue is a page

`courses.html` lists the fourteen courses from `COURSES`, `PATHWAYS`, and `LABS` in `src/learn/map.js`. Each `lead` is the opening line already printed on that course's index. Lesson counts are `course.lessons.length`. Laboratory counts are the `LABS` entries for that course, and those counts match the HTML files in each `labs/` directory. Search compares the title and the lead. The pathway filter uses the pathway that lists the course. Planned pathways have no courses, so they are not filter choices.

Each course sits on one pathway. Courses 01, 03, and 04 are on pathway 01, because the old homepage said Courses 03 and 04 open from that path and Course 04's own page says it does not finish pathway 04. Course 02 is pathway 02. Course 06 is pathway 03. Courses 05 and 10 are pathway 04, because the old homepage said Course 10 adds shell mechanics on that path and does not finish it. Courses 07 and 08 are pathway 05. Course 11 is pathway 06. Course 09 is pathway 07. Course 12 is pathway 08. Course 13 is pathway 09. Course 14 is pathway 10. Pathways 11 and 12 stay planned and are not links.

The homepage no longer repeats a status sentence inside another pathway. Pathway rows read `purpose`, `courses`, and `publication` from the registry. The seven research entries keep their questions, methods, quoted ShellBench figures, repository links, and limits. The lesson map in Your learning is folded shut so the front door is not the full lesson grid. Progress keys were not renamed. Anchor jumps are instant. `src/app.js`, `src/stage.js`, `src/rooms.js`, and `src/balance.js` were not edited.

Course laboratories, the named laboratory list, the viva questions, and the seven study records are folded on the homepage. The sentences stay in the page. The ShellBench medians, 5.66%, 5.7%, 14.3%, and 32 of 33, stay visible beside that study. Each study still shows its repository link when folded. A direct link to a heading inside a fold opens that fold in current Chrome. The extra space under the footer lets About scroll clear of the sticky header.

## 2026-12-04 - Course reading uses one shell, and the lesson text stays

Course indexes, lessons, assessments, and oral pages share the editorial surface. Laboratories stay on the dark surface. The shared behaviour is `src/learn/reading.js`, called from `src/learn/course-boot.js`. It adds a breadcrumb, a course-facts row, a collapsible lesson path, an outline when a page has between three and sixteen headings, a code copy control, and a scroll region around tables. It does not rewrite equations, numbers, citations, or progress keys.

A course index is only a document whose address ends at `index.html` and whose body says `data-lesson="index"`. An assessment or oral page that copied that attribute is not given the course-index panel and is not given a lesson neighbour. Course 14 still has lessons 00 to 20. The first lesson has no previous lesson. The last lesson has no next lesson. Opening a laboratory does not mark a lesson.

Progress text counts lessons whose stored status is completed or mastery. A visit remains in progress. The fraction is `done` of `lessonTotal` from the existing record. No duration, rating, instructor, or certificate is added. `academy-course-01` through `academy-course-14` and `academy-learn-v1` keep their names. `src/app.js`, `src/stage.js`, `src/rooms.js`, and `src/balance.js` were not edited.

## 2026-12-04 - Laboratories share one instrument bench

There are 167 laboratory pages, and `LABS` in `src/learn/map.js` names the same files. Courses 02 to 12 use `class="course lab wide"`. Courses 13 and 14 use `data-lab` without the lab class. Course 01 is the vector laboratory, with its own layout. The shared bench is `src/learn/laboratory.js`. Each course's laboratory script calls it after the page has drawn. It groups the existing title, limit, picture, parameters, and readout. It does not change a formula, a course identifier, or a progress key.

The bench uses the existing dark tokens: page `#0d0d0e`, stage `#09090a`, ink `#ecebe8`, muted `#8d8c88`, accent `#22d3ee`, sand `#c6b59a`, and rule `#222225`. Sand remains the limit. Cyan remains the learner's control. At desktop width the parameters and the result sit on the left and the picture sits on the right. Below 860 px the order is the description, the controls, the picture, the result, then the limits. The course title comes from `COURSES`. Previous and next follow the laboratory path on the page when that path is present, and `LABS` otherwise. Reset restores the values showing when the bench opened. A control written in the HTML returns to its value attribute. A control created by the laboratory script returns to the value that script assigned. Reset dispatches the same input event. It does not change an equation. A page states SVG, WebGL, or both only when that drawing is in the document. Course 06 keeps its existing camera and adds Reset view back to yaw 0.8 and pitch 0.4. `src/app.js`, `src/stage.js`, `src/rooms.js`, and `src/balance.js` were not edited.

## 2026-12-04 - My Learning reads one local progress record

`academy-learn-v1`, `academy-course-01` through `academy-course-14`, and `studio-arrows-cleared` keep their names. No new key was added. The resolver in `src/learn/progress.js` only reads. It does not rewrite a stored record, and it does not drop unknown fields. `saveLearn` still normalises `academy-learn-v1` when a lesson is opened or a mastery check is saved. A record that is only read stays as it was stored.

`academy-learn-v1` is `{ version: 1, items, reviews, recent, days, last }`. Each item is keyed `courseId:lessonId` and may hold `status`, `check`, and `masteryAt`. `recent` holds at most eight `{ id, href, title, at }` entries. `last` is one such entry. `normaliseState` stores a missing `at` as 0. An `at` of 0 is not treated as a learner action. Each legacy key `academy-course-NN` is `{ visited: string[], complete: string[] }`. `studio-arrows-cleared` is the 40-room Studio record. It is shown on the dashboard and it does not choose an Academy destination.

Opening a lesson writes that lesson into the legacy `visited` list and, through `noteVisit`, into `last`, `recent`, and `days`. The learn status becomes `in-progress` only when it was not already `completed` or `mastery`. Marking a lesson appends its id to the legacy `complete` list. That is a mark, not mastery. Mastery is two correct stages of the mastery check, stored by `noteMastery` as status `mastery` and `masteryAt`. A laboratory page returns before `noteVisit`. Opening a laboratory does not mark a lesson, and a laboratory address is never a Continue destination.

A course is completed when every published lesson is marked or mastered. Mastery is not required for that. A course is in progress when any visit, mark, or mastery exists and the course is not completed. Otherwise it is not started. No course uses a different completion rule in code. The displayed sentence names the separate counts. A visit with no mark reads `Started. 1 lesson visited. 0 of N lessons marked.` The state value remains in progress. A mark or a mastery check reads `In progress` and states the visited, marked, and mastery counts separately. Completion reads `Completed. K of N lessons marked or mastered.` The bar still uses marked plus mastered. Visits are not added into that count. The earlier reading note that progress text counted only completed or mastery is superseded for the sentence. The stored fields are unchanged.

Continue is one function, `resolveContinue`. The homepage header, the My Learning feature, a course row only when that row is the same lesson, the course-index header and panel, and the lesson progress control all use it. The previous and next links on a lesson stay the neighbouring files. A positive `at` on `last`, on `recent`, or on `masteryAt` selects the newest lesson that still exists. If `last` shares that time and is not a laboratory, it wins. Equal times otherwise break by course id, then lesson id. The address is the current file in `src/learn/map.js`, including when the stored address is stale but the id still matches. If no positive time exists, the lowest in-progress course id is used. Inside it, Continue opens the last lesson in curriculum order whose status is in progress. If none of those lessons is only visited, it opens the first lesson that is not marked and not mastered. A scoped call for one course returns Review on the course index when that course is complete, and Open on the index when it is not started. An unknown course id returns the catalogue. With no Academy progress at all, the label is `Start learning` and the address is `courses.html`. When every course that has a record is complete and another course is not started, the label is `Open` plus that course's short name, and the address is the lowest such course index, not a lesson. When every published course is complete, the label is `Browse courses`. A resume may open a lesson that is already marked, because that was the last real action.

My Learning stays the `#your-learning` section on `index.html`. There is no separate learning page. The section states that the record is in this browser only, is not an account, and is not a grade, a certificate, or a qualification. With no stored progress it does not invent a last lesson. It links to the catalogue, to Course 01, and to `#paths`. The overview counts courses started, courses completed, lessons marked, and lessons mastered. It does not show a streak, hours, points, or a date. Filters are All courses, In progress, Completed, and Not started. Pathway lines keep the publication word first. A partly open pathway stays partly open when every course now published on it is completed in this browser. Another tab's `storage` event repaints the homepage and a course page. Blocked storage is reported and the catalogue link remains. `src/app.js`, `src/stage.js`, `src/rooms.js`, and `src/balance.js` were not edited. Course numbers, titles, addresses, pathways, and lesson text were not edited.

## 2026-12-04 - The research hub quotes stored records and does not rerun them

`research.html` and the seven project pages are generated from `src/learn/research.js`. The homepage keeps `#projects` and `#research`, and it keeps the seven study titles. The hub is the place that shows the audited revision and the stored numbers. The learn-map entry for each study stays `planned`, because an interactive module is still not open.

The numbers are the ones already in `docs/SOURCE_AND_EVIDENCE_REGISTER.md` and the project dossiers. They were not recomputed. Local checkout HEAD on 4 December 2026 matched the audited commit for diaphragm `32c8121`, ShellBench `e3a724f`, ShellForm `063352b`, ShellLab `1375fb3`, ribs `d2f850e`, diagrid `1f64840`, and pavement `86d2952`. The remotes were not fetched. The research repositories were not edited.

A hand-calculation frame readme and a plate height-map stay off the public index. Cyclic NiTi laboratory records were not opened, so they are not presented as data. An in-sample R2, a synthetic waveform, and an A1-A3 inventory stay inside those limits. No publication, funder, or laboratory validation was added.

## 2026-12-04 - Phase 7 checks the integrated Academy and does not republish it

Course index facts now name the count once. The label is Lessons or Laboratories, and the value is the number. The old line repeated the word, as in "Lessons" followed by "9 lessons". Titles and curriculum counts were not rewritten.

The NiTi dissipation minimum on the project page is `-1.700029006457271e-15 MJ/m³`. The stored field remains `meta.minimum_cyclic_dissipation_MPa` in `data/pareto_canopies.json`. MPa and MJ/m³ are the same unit for this energy density. The page says the check was not rerun. The number was not recomputed in this pass.

The homepage keeps the anchors `#paths`, `#your-learning`, `#laboratories`, `#projects`, `#research`, and `#about`. Method detail, pathway course lists, Studio's five chapters, and the tool names sit in closed disclosures. At 390 by 844 the page was 9,314 px high, with no horizontal overflow, after a pathway grid fix. An earlier mobile rule put the title and the Open link in the same grid cell, so the words overlapped. The later rule gives the title its own column. The page is still about eleven viewport heights. Cutting it to eight would hide a study, a status, or a limitation, so that cut was not made.

A laboratory `#main` can take the skip link. `ensureSkipTarget` sets `tabindex="-1"` when the attribute is missing. Course pages already did this in `bootLearning`. The bending laboratory was checked in Chrome: after the skip link, the focused element is `main`.

The research repositories were not edited. Nothing from this pass was staged, committed, or pushed.

## 2026-12-08 — Course pages follow the pathway registry

The fourteen courses stay the published set. Pathways 01 and 02 are available. Pathways 03 to 10 are partly open and are not finished. Pathways 11 and 12 stay planned and are not links. Course indexes, application pages, the page generators, and the closing lessons of Courses 01 and 02 now say that. Older paragraphs in this file stay as the record of the day each course was added.

The Course 09 mode laboratory keeps the requested mode inside the storey count. A two-storey building has two shapes. Mode 3 is shown as mode 2, and the readout says the request was outside the set. The two-storey ratios stay (1, (1+sqrt(5))/2) and (1, (1-sqrt(5))/2). Three storeys still use the sine shape.

Course 10 still marks the plate formula and the Zoelly pressure for a primary text. The Scordelis journal PDF was not opened. Those limits stay. No course was added. `src/learn/map.js` was not edited. The forty-room Studio was not edited.

## 2026-12-08 — Pathways 11 and 12 have courses

Course 15, Scientific Research and Publication, opens pathway 11. The teaching beam is the Course 14 case: 8 m, 12000 N/m, reactions 48000 N, midspan moment 96000 N m, bending stress 72 MPa, downward deflection 8/525 m. Self-weight is omitted. Publication is not offered. The mark key is `academy-course-15`.

Course 16, Advanced Research Specialisations, opens pathway 12. It names Courses 09 to 13 and the seven hub studies. The ShellBench one-decimal figures 5.7 and 14.3 are the stored fractions 0.0566346 and 0.143377. They are not recomputed. Shake-table tests and field measurements opened in this course are zero. The specialisations are not finished. The mark key is `academy-course-16`.

Both pathways are available now, with the same status as pathways 01 and 02. Publication is not offered, and the studies are not rerun. Keys `academy-course-01` through `academy-course-14` are unchanged. The forty-room Studio was not edited.

## 2026-12-08 — The colour scheme matches the surface

Editorial pages use the light page. Their colour-scheme meta now says light, including when JavaScript has not run. Laboratory pages and Studio stay dark. A laboratory is a page under `labs/`, a body with the `lab` class, a `data-lab` attribute, or `data-lesson="lab"`. The page generators for Courses 08 to 16 use the same split, so a later render does not put a dark scheme back on a light lesson.

The catalogue tells a new learner to begin with Course 01. Studio is the picture of those first ideas, and it does not replace the lessons. Pathways 03 to 10 are available now. Each published course is the whole path. A design-code check or a research campaign can still sit outside the course.

## 2026-12-08 — A published course is not the whole path

Pathways 01 and 02 stay available to begin. Pathways 03 to 12 are partly open. Courses 15 and 16 stay published, so pathways 11 and 12 keep their links. Planned would hide those courses. Partly open means the course is open and the path is not finished. A design-code check, a research campaign, a validated material law, and a whole-life building assessment stay outside the courses. The supplemental AI thread is not a course. Keys `academy-course-01` through `academy-course-16` are unchanged. The forty-room Studio was not edited.

## 2026-12-08 — The first screen names where to begin

The homepage hero states that the pages are free, who they are for, and that a figure is checked against a hand value. Three doors follow: Course 01, the learning record in this browser, and the catalogue. Studio stays one click away and does not replace the lessons. The pathway list and the research figures remain on the same page because the tests still require those sentences there.

## 2026-12-08 — The Living Engineering Atlas is a presentation layer

The public shell uses one token file, `src/atlas/tokens.css`. The homepage beam calls the Course 14 functions in `courses/14-research-software-reproducibility/js/repro.js`. It does not add a second formula. At 12000 N/m the readouts are 48 kN, 96 kN m, 72 MPa, and 8/525 m. At 18000 N/m they are 72 kN, 144 kN m, and 108 MPa. The load slider stays inside 1000 to 30000 N/m, step 500.

Pathway rows are generated from `src/learn/map.js` onto `pathways.html`. The homepage keeps a count of that registry and does not repeat each purpose. Research evidence that the homepage already stated stays on the homepage. The research hub is still generated from `src/learn/research.js`.

Progress keys are unchanged. Lesson bodies and laboratory pages are not restyled in this pass. `studio.html` and the room engine are not edited. The work sits in an integration copy. The original checkout was not modified and was not published.

## 2026-12-08 — Lesson visuals call the course functions

The registry has 264 lessons in 16 courses, not 248 in 14. Each lesson page now loads `src/atlas/visual/mount.js`. The picture uses the course module named in `src/atlas/visual/plan.js`. The lesson prose stays. A prediction hides the numbers until the learner chooses. The check does not mark the lesson. On the Course 05 shear lesson the default 12 kN load at 2 m reads 8 kN, 4 kN, and 16 kN m. Moving it to 4 m swaps the reactions and keeps the moment. That is `beamReactions` and `momentPointNm`. The page does not run Python, CalculiX, OpenSees, or pymoo.

## 2026-12-08 — Courses 11 to 14 use their own functions

Course 11 separates the classroom return map from a calibration. Changing E in the page is not an identified parameter. Course 12 shows the beam stress beside `teachingGp` and nine `gridPoints` designs. Those nine are not the global front, and pymoo does not run. Course 13 keeps A1-A3 still when transport distance changes, and does not call a member total a building LCA. Course 14 shows the closed form, the integral, the seed, and a teaching fingerprint that is not SHA-256. The coverage table names every lesson's scene and does not mark an unopened lesson as browser-checked.

## 2026-12-09 — The release keeps one registry and does not restyle the room engine

Courses 15 and 16 nested pages were loading `css/course.css` from the lesson or laboratory folder. The file is `../css/course.css`. Lesson 06 of Course 15 linked `labs/limits.html`, which is not a page. It now links the manuscript beam laboratory, and that readout names the omitted shear, self-weight, material limit, and code check already stated in the lesson.

The lesson figure stays next to the stand. The header Continue link is the one continue control. The article no longer repeats it. A number field on a lesson figure uses the night ink on `#10161c`, because the light course input rule was painting over it. Studio room names in the map stay on one line. Room order, starts, and `studio-arrows-cleared` are unchanged. The only studio script edit is the hint sentence in `src/app.js`.

`.nojekyll` tells GitHub Pages to serve the files as they are. The sample PDFs in Course 02 and `courses/06-computational-geometry/samples/shell.svg` are not part of this release.

## 2026-12-09 - All twelve pathways are available

Pathways 03 to 12 were marked partial after their courses were published. That label was read as the course being unfinished. The courses are published, and each pathway has a destination, so all twelve pathways are now `available`. A limit such as "not a design-code check" or "not ShellForm" stays in the purpose. It is no longer a partly-open badge.

## 2026-12-09 - The public README follows the registry

The README and the three boards now state sixteen taught courses, 264 lessons, 175 laboratories, and twelve available pathways. Pathways 01 and 02 remain the two a learner begins. `scripts/make_readme_boards.py` reads those sentences from the homepage and from `pathways.html`. It no longer expects two open paths, eight partial paths, and two planned paths. The pieces board shows 16 and 12. `README.md` is stored with LF line endings so the heading check can see `# studio` at the start of the file.

## 2026-12-10 - Studio explains the check, and the record can move

Before this pass, Try wrote one sentence into the feedback line. The first three rooms did not show a live residual. After this pass, `push`, `still`, and `match` keep the same goals. A miss names the leftover component. A pass states why and links the lesson. Verification details shows the condition, the residual, and the tolerance. `HOLD` is still 0.18. `judge()` is still the check.

The record still uses `studio-arrows-cleared`, `academy-learn-v1`, and `academy-course-01` through `academy-course-16`. IndexedDB mirrors them. A downloaded JSON file can be opened on another device. A skip is stored apart from a cleared room and is not mastery. A card reads "Personal learning record. Not a certificate." The hash is FNV-1a, not SHA-256. The pages do not upload the record.

## 2026-12-10 - The Studio is a bench beside the picture

On a wide screen the force picture stays on the left and the live check, the task, and Try stay in a panel beside it. On a narrow screen they stack, and the picture keeps a bounded height so the buttons are not covered. Help and the theme control sit in the header instead of over the page. The pass and fail rule is unchanged.

## 2026-12-18 - The Course 08 column factor is not an Euler screen

`column_buckle.inp` places 1000 N in the static step. The `*BUCKLE` step has no `*CLOAD`. CalculiX scales the load written in the buckling step, so the printed factor is not an Euler multiplier of that 1000 N. Windows 2.22 printed 732.8435, Ubuntu 2.21 parsed a non-finite first factor, and Windows 2.24 `ccx_i4_static` printed 18.43138. The band from 50 to 5000 described the 2.22 print. It was withdrawn. The page check remains the analytical Euler load. The buckling comparison that does put a reference load inside `*BUCKLE` is the Course 10 simply supported S8R plate against `plate_ncr`.

## 2026-12-18 - Cable net, coincident dashpots, and the plate mesh study

The two-cable joint stays one free node. The teaching cable net is a separate 4 by 4 triangulated network with a fixed boundary and four free nodes. Its coordinates come from the force-density matrix. The net is not a shell.

Course 09 storey dashpots now join nodes that share a coordinate. The 0.05 used to size each dashpot is the ratio of one oscillator. The building modal ratios are about 0.0223, 0.0623, and 0.0901. They are not relabelled as 5 percent.

The S8R plate holds w = 0 on every edge, u = 0 on x = 0, and v = 0 at one node. On CalculiX 2.24 the lowest factors on 8, 12, 16, and 24 divisions were 71.54751, 71.67249, 71.67924, and 71.67884. The 24 by 24 mesh is not closer to `plate_ncr` than the 16 by 16 mesh. Asking for one factor did not always return that lowest mode, so the deck asks for four. The eigenvalue is not a collapse load. ParaView was not opened.

## 2026-12-18 - Analysis setup, the page generator, and the full Python directories

The coincident dashpot nodes were already in place. The helper still created a transient analysis, and the caller then set the constraint handler again. OpenSees printed `can't set handler after analysis is created`. The helper now only adds the node, the constraint, and the element. The analysis object is created once, after the model and the loads. Each public solve still starts with `wipe()`.

`courses/10-shell-mechanics/python/render_pages.py` kept an old short copy of `project/run_project.py` in its write map. Running the generator would have replaced the maintained runner. That entry was removed. The generator checks that the runner is present and contains the cable-net solve, and it does not write the file.

The GitHub pytest step had named three files. Course 08 matched the local 19 tests. Course 09 ran `test_portfolio.py` (9) and omitted `test_dynamics.py`. Course 10 ran `test_solver_projects.py` (7) and omitted `test_shell.py`. The step now collects and runs each course test directory. `REQUIRE_SOLVERS=1` still turns a missing CalculiX or OpenSeesPy import into a failure. No test is excluded to keep the job green.

## 2026-12-18 - Courses 11 and 12 share one NiTi forward model

`niti_update` stays the isothermal signed-martensite step. Two thresholds are fitted on a synthetic 0.03 cycle and scored on a synthetic 0.045 cycle. A forward-only path does not identify the reverse threshold. A noise shift is applied to a whole history, not to independent points. The resulting range is not a confidence interval. A one-dimensional wire search minimises mass and minus cycle energy under a force gap. It is not a damper design and it does not run inside OpenSees or CalculiX. No coupon was added. The model still has no fatigue damage.

The whole-history offset was first named `cycle_bootstrap`. That name overstated the calculation. The function is now `whole_history_offset_ensemble`. The old name remains as a deprecated alias. The wire search accepts the fitted parameter object. A central difference checks each smooth branch of the discrete update, and invalid parameters raise ValueError instead of being clipped.

## 2026-12-23 - The NiTi update enters a linear truss through OpenSees UniaxialMaterial

The signed-martensite update stays one-dimensional and isothermal. It is placed in a pin-jointed braced truss whose direction cosines stay at the original axes. The OpenSees interface is `UniaxialMaterial`, compiled into a Tcl interpreter built from v3.8.0. The OpenSeesPy wheel is not the loader. CalculiX is not given a three-dimensional mapping of this law. SelfCentering and Steel02 remain the diagrid fuses. A closed-cycle energy match after the elastic bars unload is not a fatigue result.

