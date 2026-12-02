# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# The repair for exercises/lesson07_degrees_bug.py.
# math.cos and math.sin take radians. math.radians does the conversion.

import math

load_kN = 10.0
theta_a_deg = 150.0
theta_b_deg = 45.0

theta_a = math.radians(theta_a_deg)
theta_b = math.radians(theta_b_deg)
cos_a = math.cos(theta_a)
sin_a = math.sin(theta_a)
cos_b = math.cos(theta_b)
sin_b = math.sin(theta_b)
det = cos_a * sin_b - cos_b * sin_a
tension_a = (-load_kN * cos_b) / det
tension_b = (load_kN * cos_a) / det
residual_x = tension_a * cos_a + tension_b * cos_b
residual_y = tension_a * sin_a + tension_b * sin_b - load_kN
print("Cable A:", tension_a, "kN")
print("Cable B:", tension_b, "kN")
print("Residual X:", residual_x, "kN")
print("Residual Y:", residual_y, "kN")
