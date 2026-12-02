# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Lesson 06 worked program. The equations match python/foundations.py.
# Theta is measured from +x, anticlockwise. Positive y is up.

import math

load_kN = 10.0
# Cable A rises 30 degrees above the negative horizontal.
# From the positive x-axis, anticlockwise, that direction is 150 degrees.
theta_a_deg = 150.0
# Cable B rises 45 degrees above the positive horizontal.
theta_b_deg = 45.0

theta_a = math.radians(theta_a_deg)
theta_b = math.radians(theta_b_deg)
cos_a = math.cos(theta_a)
sin_a = math.sin(theta_a)
cos_b = math.cos(theta_b)
sin_b = math.sin(theta_b)

# [ cos A  cos B ] [TA] = [ 0    ]
# [ sin A  sin B ] [TB]   [ load ]
det = cos_a * sin_b - cos_b * sin_a
if abs(det) < 1e-12:
    raise ValueError("the two directions are parallel, so two cables along them cannot balance a general load")

tension_a = (-load_kN * cos_b) / det
tension_b = (load_kN * cos_a) / det

force_a_x = tension_a * cos_a
force_a_y = tension_a * sin_a
force_b_x = tension_b * cos_b
force_b_y = tension_b * sin_b
residual_x = force_a_x + force_b_x
residual_y = force_a_y + force_b_y - load_kN

print("Cable A:", tension_a, "kN")
print("Cable B:", tension_b, "kN")
print("Residual X:", residual_x, "kN")
print("Residual Y:", residual_y, "kN")

if tension_a < -5e-4 or tension_b < -5e-4:
    print("A negative result means compression. A cable cannot carry that.")
else:
    print("Both results are tension, which a cable can carry.")
