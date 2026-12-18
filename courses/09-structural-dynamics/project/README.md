# Course 09 project

The page does not run OpenSeesPy. Paths are resolved from this script, so the shell can start in another directory.

```
python -I path/to/project/run_project.py
python -I path/to/project/run_project.py --check
python -I path/to/project/run_project.py --solve
python -I path/to/project/run_project.py --all
```

No arguments prints the historical oscillator, the refused plastic demand, and the diaphragm check. `--check` prints the closed-form period and the three shear-building frequencies and says whether OpenSeesPy imports. `--solve` runs the solvers and writes `project/out/three_storey.csv`. `--all` also writes four PNG figures. `project/out/` is gitignored.

## Environment

Python 3.12. The course requirements are numpy, scipy, matplotlib, and pytest. OpenSeesPy 3.8.0.0 was the local solver. Do not install packages into a global interpreter if a project environment already exists. The checked local interpreter is `C:\Users\ASUS\Research\studio-implementation-2026-12-17\py312-test\Scripts\python.exe`.

## Model

One mass of 1000 kg and one stiffness of 1e6 N/m, then the same pair in each storey of a three-storey shear building. Each storey dashpot is `c = 2 * 0.05 * sqrt(k m)`, about 3162.3 N s/m. The 0.05 is the ratio of one oscillator with this k and m. It is not the modal ratio of the building. Because C follows K, the modal ratios are about 0.0223, 0.0623, and 0.0901. Each dashpot joins two nodes at the same coordinate. The ground acceleration is `0.5 sin(2 pi t / 0.2)` m/s^2 for `t <= 0.2` s and zero after that. It is synthetic. It is not a recorded earthquake.

OpenSees uses `UniformExcitation` in direction 1, Newmark gamma = 1/2 and beta = 1/4. Nodal displacement, velocity, and acceleration are relative to the ground. Absolute acceleration is relative acceleration plus the ground acceleration.

The independent check is a matrix Newmark step on

```
M = 1000 I
K = 1e6 * [[2, -1, 0], [-1, 2, -1], [0, -1, 1]]
```

with `C` the same pattern as `K` scaled by the storey dashpot. It does not call OpenSees.

## Checked result

Closed-form frequencies are about 14.0735, 39.4330, and 56.9823 rad/s. OpenSees matches them, and the mode-shape order matches `uniform_shear_shape`.

On `dt = 0.002` s for 0.4 s, the largest absolute gap between OpenSees and the matrix Newmark was about 3e-17 m. The peak relative displacement was 0.003092 m. At 0.4 s the roof was 0.001510 m. The same roof at `dt = 0.01` s was 0.001499 m. The difference is about 1.2e-5 m. Average acceleration did not blow up. The two histories are still not the same number, so stability is not a claim of arbitrary time-step accuracy.

Each dashpot joins two nodes that share a coordinate, so the `zeroLength` element has no length. OpenSees does not print `ZeroLength::setDomain` for a 1 m span. The storey stiffness stays in the truss. Moving those truss nodes together would change the spring, which is a different change.

The dashpot helper adds the coincident node, the constraint, and the element. It does not create an analysis. After the masses and the load pattern exist, one call sets the constraint handler, numberer, system, test, algorithm, and Newmark integrator, then creates the transient analysis. An earlier version created that analysis inside the dashpot helper and then set the handler again, which printed `can't set handler after analysis is created`. Each solve starts with `wipe()`, so a second solve in the same process does not keep the previous handler.

## Outputs

`three_storey.csv` columns are time in seconds, ground acceleration in m/s^2, and for each floor the relative displacement in metres, relative velocity in m/s, relative acceleration in m/s^2, and absolute acceleration in m/s^2. The plots are the ground acceleration, the relative floor displacements, the absolute floor accelerations, and the OpenSees mode shapes. The mode-shape figure is the solver eigenvector, scaled to a unit peak. It is not a static deflection.

## Limits

No recorded earthquake, no code spectrum, no geometric stiffness, no laboratory specimen. A passing comparison is not professional competence.
