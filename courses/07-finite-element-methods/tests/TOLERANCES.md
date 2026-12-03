# Tolerances

Educational text CC BY 4.0, Syed Nafiz Reja Hasib.

A passing test checks the coded model. It does not establish that every engineering application of that model is valid.

## Closed forms

The one-element bar stiffness is an identity: `EA/L` times `[[1, -1], [-1, 1]]`. For the classroom numbers, `E = 200e9` Pa and `A = 500e-6` m^2 give `EA = 1e8` N exactly in binary floating point, so the matrix is compared with `==`.

The end-loaded bar tip is `P L / (E A) = 0.0008` m. The absolute allowance on that displacement is `1e-15` m, which is a few units in the last place of a number near `1e-3`, not an engineering percent.

Bar strain is that tip divided by `L`. Stress is `E` times strain, and also `P/A = 80e6` Pa. The relative allowance `1e-12` covers one rounding of a product near `1e8`.

Support reactions of `40000` N, `12000` N, and `6000` N use an absolute allowance of `1e-6` N. The elimination residual on these systems is far smaller. `1e-6` N is `2.5e-11` of the `40 kN` bar load. It is there so a one-ulp force is not called a failure, and so a wrong load of even one newton still fails.

The cantilever moment magnitude is `P L = 24000` N m. The absolute allowance is `1e-4` N m. Positive rotation is anticlockwise, and the support applies `+P L` in that direction. The reported `reaction_moment_n_m` stores the opposite of that component, so the expected value is `-24000` N m.

Cantilever displacement and rotation use relative `1e-12` and absolute `1e-15`. They are the Hermite element on one span, which reproduces `P L^3 / (3 E I)` and `P L^2 / (2 E I)`.

## Zero stress and rigid modes

A rigid translation or a small rigid rotation of a constant-strain triangle has zero strain in exact arithmetic. The stress allowance is `1` Pa. The patch stress is `80e6` Pa, so `1` Pa is `1.25e-8` of that signal. It covers roundoff in `B`, whose entries are reciprocals of lengths, times `D` of order `1e11` Pa.

The same `1` Pa allowance is used for the plane-stress components that the uniaxial strain `[0.0004, -nu * 0.0004, 0]` must make zero. The axial component uses relative `1e-12` against `E * 0.0004`.

Truss symmetry and `K d` on a rigid mode use `1e-6` N/m or `1e-6` N. Member forces in the example are thousands of newtons. Direction cosines such as `0.6` and `0.8` are not all binary fractions, so exact bitwise symmetry is not required. `1e-6` is still far below a newton on a `2e7` N/m entry.

Free-degree residuals of the assembled truss use `1e-4` N. Those degrees of freedom were solved, so a residual of a ten-thousandth of a newton is roundoff, and a missed load of `12 kN` would not hide inside it.

The reduced bar residual uses `1e-6` N. Column sums of `K u - F` use the same `1e-6` N because the free bar has a rigid translation in its kernel, so the applied load and the support force must cancel.

## Solver agreement

Gaussian elimination, `numpy.linalg.solve`, and SciPy sparse LU are compared on the reduced two-degree bar. Relative `1e-9` and absolute `1e-12` m are both required. The matrix condition is about `6.85`, and the displacement is `0.0004` m. A relative gap of `1e-9` is many orders above machine epsilon times that condition, and still small beside the `0.0008` m closed form. The residual allowance on that system is `1e-6` N.

A singular matrix must raise `ValueError` and the message must say that no artificial spring is added. The test does not accept a tiny diagonal fix.

## Mesh and twins

Structured mesh counts are exact integers from `id = row * (columns + 1) + column`. They are not a Gmsh result.

The Gmsh test runs only when `import gmsh` succeeds. It checks that the source label is `gmsh`, that triangles refer to node indices in range, and that at least one triangle exists. It does not lock a node count. If Gmsh is absent the test skips. A skip is not a successful mesh.

Plane-stress cantilever tips must rise by more than `1e-5` m from 2 to 4 columns and from 4 to 8 columns. The finest tip must stay below half of `P L^3 / (3 E I) = 0.0048` m. That last bound is a model-form check, not a discretisation tolerance. Making it looser would hide the fact that the triangle is not the beam.

The JavaScript twin is compared with the Python snapshot by `abs(js - py) <= 1e-8 + 1e-9 * max(abs(js), abs(py))`. That bound is for two implementations of one snapshot. It is not the analytical tolerance above. Stresses near `80e6` Pa may differ by about `0.1` Pa under that rule. The analytical stress tests are tighter.
