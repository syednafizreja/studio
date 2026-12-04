# Verification matrix

Educational text CC BY 4.0.

| Check | Quantity | Gate | What it does not prove |
| --- | --- | --- | --- |
| Beam identity | closed form against M y / I | 1e-9 MPa | a code check |
| Reference section | snapshot stress, carbon, and deflection | JavaScript twin within 1e-8 + 1e-9 times the magnitude | the diagrid canopy |
| Scaling | breadth 0.12 m maps to 0.25 | exact unit-interval arithmetic | that the optimiser is well scaled |
| Slope | analytical depth slope against a central difference | relative gap below 1e-6 | every step size |
| Quadratic step | one gradient step from 0.1 with rate 0.2 | lands at 0.22 | global optimality |
| KKT example | multiplier for the bound x at least 0 | equals 2 | a structural optimum |
| Leakage table | random R2 against grouped R2, 4 test rows each | grouped score is worse | the beam Gaussian process |
| Coverage table | 20 rows, kappa 1.96 | coverage is not 0.95 and false-safe count is at least 1 | zero risk |
| Outside prediction | GP standard deviation at depth 0.08 m | larger than the inside query at 0.36 m | a calibrated interval |
| Project | three pymoo seeds, then the analytical beam | candidates re-evaluated; versions recorded | a global Pareto front |

Tolerances are absolute unless a relative slope gap is named.
