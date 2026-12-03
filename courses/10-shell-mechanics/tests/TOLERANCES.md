# Tolerances

Tripod and cable coordinates: 1e-12 m. Residuals: 1e-9 N.
Curvature identities: exact to 1e-12.
Cantilever tip versus -0.001 m: relative 0.01. Root RF z versus 10 N: absolute 1e-4 N.
Scordelis vertical displacement versus 0.3024: relative 0.05, and the n = 4 error smaller than the n = 2 error.
NLGEOM tip versus the linear tip: relative 1e-4 and absolute 1e-8, and within 1 percent of -0.001 m.
Newton converged load versus 1000 N: absolute 1e-6 N.
Plate and Zoelly closed forms: absolute 1e-2 in their units, against the same function.

A skipped solver is not a pass of a solver row. pytest skips those tests when ccx is absent.
