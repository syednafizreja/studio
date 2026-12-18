# Tolerances

Tripod and cable coordinates: 1e-12 m. Residuals: 1e-9 N.
Curvature identities: exact to 1e-12.
Cantilever tip versus -0.001 m: relative 0.01. Root RF z versus 10 N: absolute 1e-4 N.
Scordelis vertical displacement versus 0.3024: relative 0.05, and the n = 4 error smaller than the n = 2 error.
NLGEOM tip versus the linear tip: relative 1e-4 and absolute 1e-8, and within 1 percent of -0.001 m.
Newton converged load versus 1000 N: absolute 1e-6 N.
Plate and Zoelly closed forms: absolute 1e-2 in their units, against the same function.
Teaching cable net: four free nodes, 33 cables, positive lengths and tensions, residual under 1e-8 N. Boundary z stays 0.
S8R plate buckling: relative error of the critical line load versus plate_ncr under 0.02 on 8, 12, 16, and 24 divisions. The centre mode is transverse. A finer mesh is not required to be closer.

A skipped solver is not a pass of a solver row. pytest skips those tests when ccx is absent. With REQUIRE_SOLVERS=1 a missing solver is a failure.
