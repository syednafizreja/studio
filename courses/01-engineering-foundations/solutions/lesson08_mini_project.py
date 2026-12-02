# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Mini project solution. Assumptions are in solutions/README.md.
# Cable A: 40 degrees above the negative horizontal, so 140 degrees from +x.
# Cable B: 60 degrees above the positive horizontal, so 60 degrees from +x.
# Load: 8 kN downward. Positive y is up.

import math

load_kN = 8.0
theta_a_deg = 140.0
theta_b_deg = 60.0

theta_a = math.radians(theta_a_deg)
theta_b = math.radians(theta_b_deg)
cos_a = math.cos(theta_a)
sin_a = math.sin(theta_a)
cos_b = math.cos(theta_b)
sin_b = math.sin(theta_b)
det = cos_a * sin_b - cos_b * sin_a
if abs(det) < 1e-12:
    raise ValueError("the two directions are parallel, so two cables along them cannot balance a general load")

tension_a = (-load_kN * cos_b) / det
tension_b = (load_kN * cos_a) / det
residual_x = tension_a * cos_a + tension_b * cos_b
residual_y = tension_a * sin_a + tension_b * sin_b - load_kN
print("Cable A:", tension_a, "kN")
print("Cable B:", tension_b, "kN")
print("Residual X:", residual_x, "kN")
print("Residual Y:", residual_y, "kN")
