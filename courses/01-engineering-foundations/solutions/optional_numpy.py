# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Optional. The course does not require NumPy. The standard-library solve is lesson 06.

import math

load_kN = 10.0
theta_a = math.radians(150.0)
theta_b = math.radians(45.0)
cos_a = math.cos(theta_a)
sin_a = math.sin(theta_a)
cos_b = math.cos(theta_b)
sin_b = math.sin(theta_b)

try:
    import numpy as np
except ImportError:
    print("NumPy is not installed. That is fine. Run solutions/lesson06_cable_joint.py.")
else:
    matrix = np.array([[cos_a, cos_b], [sin_a, sin_b]])
    tensions = np.linalg.solve(matrix, np.array([0.0, load_kN]))
    print("Cable A:", float(tensions[0]), "kN")
    print("Cable B:", float(tensions[1]), "kN")
    print("This is the same matrix as the standard-library program.")
