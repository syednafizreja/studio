# Laboratory inventory and tests

The registry lists 175 laboratories. An earlier note of 167 is not this tree. Each row is the file named by `LABS` in `src/learn/map.js`.

The shared instrument moves the existing picture, controls, and readout. It does not replace the calculation. A typed number was added beside a range that did not already have one. A value outside the range is refused and the previous value stays.

Automated checks in `test/laboratory.test.js` require the same 175 files as the registry, and `acceptTypedValue` refuses a non-finite value and a value outside the stated range.

Browser checks in this phase opened the Course 05 shear and moment laboratory and the first Studio room. The other laboratories were read as files and were not each clicked. That limit is stated on every unopened row.

| Lab | Medium | Inputs | Ranges | Colour | Opened |
| --- | --- | --- | --- | --- | --- |
| 01 Vector laboratory | Canvas, WebGL | 0 | 0 | dark | file only |
| 02 Arrays | markup | 0 | 0 | dark | file only |
| 02 Functions | markup | 5 | 0 | dark | file only |
| 02 Loops | markup | 0 | 0 | dark | file only |
| 02 Matrices | markup | 2 | 0 | dark | file only |
| 02 Plots | SVG | 0 | 0 | dark | file only |
| 02 Roots | SVG | 0 | 0 | dark | file only |
| 02 Sweep | SVG | 1 | 1 | dark | file only |
| 02 Tolerance | markup | 1 | 1 | dark | file only |
| 03 Functions | SVG | 1 | 1 | dark | file only |
| 03 Tangent | SVG | 2 | 2 | dark | file only |
| 03 Numerical differentiation | SVG | 1 | 1 | dark | file only |
| 03 Riemann sums | SVG | 1 | 1 | dark | file only |
| 03 Gradient | SVG | 3 | 3 | dark | file only |
| 03 First-order equation | SVG | 2 | 2 | dark | file only |
| 03 Oscillator | SVG | 3 | 3 | dark | file only |
| 03 Resonance | SVG | 1 | 1 | dark | file only |
| 03 Integrators | SVG | 1 | 1 | dark | file only |
| 03 Time step | SVG | 0 | 0 | dark | file only |
| 04 Assembly | SVG | 0 | 0 | dark | file only |
| 04 Conditioning | SVG | 1 | 1 | dark | file only |
| 04 Eigenvalues | SVG | 3 | 0 | dark | file only |
| 04 Elimination | SVG | 0 | 0 | dark | file only |
| 04 Iterative solvers | SVG | 0 | 0 | dark | file only |
| 04 Least squares | SVG | 3 | 0 | dark | file only |
| 04 Modes | SVG | 1 | 1 | dark | file only |
| 04 Multiplication | SVG | 8 | 0 | dark | file only |
| 04 Pivoting | SVG | 0 | 0 | dark | file only |
| 04 QR | SVG | 0 | 0 | dark | file only |
| 04 Quadrature | SVG | 1 | 1 | dark | file only |
| 04 SVD | SVG | 4 | 0 | dark | file only |
| 05 Axial bar | SVG | 0 | 0 | dark | file only |
| 05 Bending | SVG | 0 | 0 | dark | file only |
| 05 Deflection | SVG | 0 | 0 | dark | file only |
| 05 Distributed load | SVG | 1 | 1 | dark | file only |
| 05 Equilibrium | SVG | 0 | 0 | dark | file only |
| 05 Free-body diagram | SVG | 0 | 0 | dark | file only |
| 05 Frame | SVG | 0 | 0 | dark | file only |
| 05 Joints | SVG | 0 | 0 | dark | file only |
| 05 Section | SVG | 0 | 0 | dark | file only |
| 05 Sections | SVG | 0 | 0 | dark | file only |
| 05 Shear and moment | SVG | 1 | 1 | dark | opened |
| 05 Supports | SVG | 0 | 0 | dark | file only |
| 05 Torsion | SVG | 1 | 1 | dark | file only |
| 05 Buckling | SVG | 1 | 1 | dark | file only |
| 06 Coordinates | SVG, Canvas, WebGL | 0 | 0 | dark | file only |
| 06 Transforms | SVG | 0 | 0 | dark | file only |
| 06 Intersection | SVG, Canvas, WebGL | 0 | 0 | dark | file only |
| 06 Curves | SVG | 0 | 0 | dark | file only |
| 06 Curvature | SVG | 0 | 0 | dark | file only |
| 06 Surfaces | SVG, Canvas, WebGL | 0 | 0 | dark | file only |
| 06 Normals | SVG, Canvas, WebGL | 0 | 0 | dark | file only |
| 06 Arch | SVG | 0 | 0 | dark | file only |
| 06 Topology | SVG | 0 | 0 | dark | file only |
| 06 Quality | SVG | 0 | 0 | dark | file only |
| 06 Gmsh | SVG | 0 | 0 | dark | file only |
| 06 Shell | SVG, Canvas, WebGL | 0 | 0 | dark | file only |
| 07 Continuous and discrete | SVG | 1 | 1 | dark | file only |
| 07 Shape functions | SVG | 3 | 3 | dark | file only |
| 07 Bar stiffness | SVG | 1 | 1 | dark | file only |
| 07 Assembly | SVG | 1 | 1 | dark | file only |
| 07 Boundary conditions | SVG | 1 | 0 | dark | file only |
| 07 Truss | SVG | 1 | 1 | dark | file only |
| 07 Beam element | SVG | 1 | 1 | dark | file only |
| 07 Quadrature | SVG | 1 | 1 | dark | file only |
| 07 Plane stress | SVG | 2 | 2 | dark | file only |
| 07 Constant-strain triangle | SVG | 1 | 1 | dark | file only |
| 07 Mesh | SVG | 2 | 2 | dark | file only |
| 07 Convergence | SVG | 1 | 1 | dark | file only |
| 08 Solver workflow | SVG | 2 | 1 | dark | file only |
| 08 Element selection | SVG | 1 | 1 | dark | file only |
| 08 Input deck | SVG | 0 | 0 | dark | file only |
| 08 Bar and truss | SVG | 1 | 1 | dark | file only |
| 08 Beam reactions | SVG | 1 | 1 | dark | file only |
| 08 Shell idealisation | SVG | 1 | 1 | dark | file only |
| 08 Euler load | SVG | 1 | 1 | dark | file only |
| 08 Newton residual | SVG | 1 | 1 | dark | file only |
| 08 Result fields | SVG | 1 | 1 | dark | file only |
| 08 Model builder | SVG | 1 | 1 | dark | file only |
| 08 Hysteresis | SVG | 1 | 1 | dark | file only |
| 08 Modal response | SVG | 2 | 2 | dark | file only |
| 09 Free vibration | SVG | 3 | 3 | dark | file only |
| 09 Damping ratio | SVG | 1 | 1 | dark | file only |
| 09 Resonance | SVG | 2 | 2 | dark | file only |
| 09 Base excitation | SVG | 1 | 1 | dark | file only |
| 09 Response spectrum | SVG | 1 | 1 | dark | file only |
| 09 Ground-motion signal | SVG | 0 | 0 | dark | file only |
| 09 Two degrees of freedom | SVG | 1 | 1 | dark | file only |
| 09 Mode shapes | SVG | 2 | 2 | dark | file only |
| 09 Modal participation | SVG | 0 | 0 | dark | file only |
| 09 SRSS and CQC | SVG | 2 | 2 | dark | file only |
| 09 Rayleigh damping | SVG | 2 | 2 | dark | file only |
| 09 Newmark step | SVG | 1 | 1 | dark | file only |
| 09 Hysteresis loop | SVG | 1 | 1 | dark | file only |
| 09 Time-step error | SVG | 0 | 0 | dark | file only |
| 09 OpenSeesPy oscillator | SVG | 0 | 0 | dark | file only |
| 09 Diaphragm idealisation | SVG | 1 | 1 | dark | file only |
| 10 Curvature | SVG | 1 | 1 | dark | file only |
| 10 Membrane and bending | SVG | 1 | 1 | dark | file only |
| 10 Surface normals | SVG | 1 | 1 | dark | file only |
| 10 Funicular form | SVG | 1 | 1 | dark | file only |
| 10 Force density | SVG | 1 | 1 | dark | file only |
| 10 Equilibrium residual | SVG | 1 | 1 | dark | file only |
| 10 Parametric shell | SVG | 2 | 2 | dark | file only |
| 10 Mesh to shell | SVG | 2 | 2 | dark | file only |
| 10 Thickness stiffness | SVG | 1 | 1 | dark | file only |
| 10 Linear static shell | SVG | 2 | 2 | dark | file only |
| 10 Eigenvalue buckling | SVG | 1 | 1 | dark | file only |
| 10 Imperfection sensitivity | SVG | 1 | 1 | dark | file only |
| 10 Nonlinear path | SVG | 1 | 1 | dark | file only |
| 10 Mesh convergence | SVG | 1 | 1 | dark | file only |
| 11 Stress and strain | SVG | 2 | 2 | dark | file only |
| 11 Stress tensor | SVG | 3 | 3 | dark | file only |
| 11 Elastic law | SVG | 3 | 3 | dark | file only |
| 11 Stored energy | SVG | 1 | 1 | dark | file only |
| 11 Elastic and plastic | SVG | 1 | 1 | dark | file only |
| 11 Return map | SVG | 2 | 2 | dark | file only |
| 11 Tangent comparison | SVG | 3 | 3 | dark | file only |
| 11 Cyclic hysteresis | SVG | 1 | 1 | dark | file only |
| 11 Transformation | SVG | 1 | 1 | dark | file only |
| 11 Superelastic response | SVG | 1 | 1 | dark | file only |
| 11 Free energy | SVG | 2 | 2 | dark | file only |
| 11 Dissipation check | SVG | 1 | 1 | dark | file only |
| 11 Parameter identification | SVG | 1 | 1 | dark | file only |
| 11 Material law and structural response | SVG | 1 | 1 | dark | file only |
| 12 Design space | SVG | 2 | 2 | dark | file only |
| 12 Feasible region | SVG | 2 | 2 | dark | file only |
| 12 Gradient and line search | SVG | 2 | 2 | dark | file only |
| 12 Sampling | SVG | 1 | 1 | dark | file only |
| 12 Sensitivity | SVG | 2 | 2 | dark | file only |
| 12 Monte Carlo | SVG | 1 | 1 | dark | file only |
| 12 Gaussian process | SVG | 1 | 1 | dark | file only |
| 12 Grouped validation | SVG | 1 | 1 | dark | file only |
| 12 Empirical coverage | SVG | 1 | 1 | dark | file only |
| 12 Upper confidence bound | SVG | 3 | 3 | dark | file only |
| 12 Pareto front | SVG | 1 | 1 | dark | file only |
| 12 NSGA-II seeds | SVG | 1 | 1 | dark | file only |
| 12 Chance constraint | SVG | 2 | 2 | dark | file only |
| 12 Carbon and stress | SVG | 2 | 2 | dark | file only |
| 13 Functional unit | SVG | 4 | 2 | dark | file only |
| 13 System boundary | SVG | 1 | 1 | dark | file only |
| 13 Life-cycle modules | SVG | 1 | 1 | dark | file only |
| 13 Declared unit | SVG | 2 | 0 | dark | file only |
| 13 Bill of materials | SVG | 4 | 0 | dark | file only |
| 13 A1-A3 carbon | SVG | 2 | 0 | dark | file only |
| 13 A4 transport | SVG | 2 | 1 | dark | file only |
| 13 Replacement | SVG | 3 | 0 | dark | file only |
| 13 End of life | SVG | 1 | 0 | dark | file only |
| 13 Material inventory | SVG | 4 | 0 | dark | file only |
| 13 Functional equivalence | SVG | 3 | 0 | dark | file only |
| 13 Embodied-carbon uncertainty | SVG | 2 | 2 | dark | file only |
| 13 Carbon break-even | SVG | 2 | 2 | dark | file only |
| 13 Carbon and performance | SVG | 1 | 1 | dark | file only |
| 14 Repository anatomy | SVG | 7 | 0 | dark | file only |
| 14 Git changes | SVG | 0 | 0 | dark | file only |
| 14 Configuration | SVG | 4 | 2 | dark | file only |
| 14 Dependencies | SVG | 2 | 0 | dark | file only |
| 14 Random seed | SVG | 2 | 0 | dark | file only |
| 14 File integrity | SVG | 0 | 0 | dark | file only |
| 14 Test design | SVG | 1 | 0 | dark | file only |
| 14 Engineering invariants | SVG | 4 | 2 | dark | file only |
| 14 Notebook workflow | SVG | 0 | 0 | dark | file only |
| 14 Continuous integration | SVG | 0 | 0 | dark | file only |
| 14 Logging | SVG | 1 | 0 | dark | file only |
| 14 Provenance manifest | SVG | 6 | 0 | dark | file only |
| 14 Reproducibility audit | SVG | 7 | 0 | dark | file only |
| 14 Capstone audit | SVG | 7 | 0 | dark | file only |
| 15 Manuscript beam | SVG | 2 | 0 | dark | file only |
| 15 Figure and caption | SVG | 1 | 0 | dark | file only |
| 15 Citation object | SVG | 0 | 0 | dark | file only |
| 15 Doubled load | SVG | 1 | 0 | dark | file only |
| 16 Stored carbon marks | SVG | 0 | 0 | dark | file only |
| 16 Claim and boundary | SVG | 0 | 0 | dark | file only |
| 16 Closed doors | SVG | 2 | 0 | dark | file only |
| 16 Where to read next | SVG | 0 | 0 | dark | file only |

Dark colour scheme: 175 of 175.
Pages whose text already says a solver or Python is not run in the browser: 174.

Reset is added by the instrument when the page has fields and does not already have a reset button. Keyboard use of a range is the native input. The typed number is the precise alternative. Drag is not required.
