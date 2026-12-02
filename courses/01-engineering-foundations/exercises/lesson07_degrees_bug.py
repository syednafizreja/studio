# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# This file is wrong on purpose. math.cos expects radians.
# Lesson 07 asks you to find that mistake. The repair is in solutions/lesson07_degrees_fixed.py.

import math

load_kN = 10.0
theta_a_deg = 150.0
theta_b_deg = 45.0

cos_a = math.cos(theta_a_deg)
sin_a = math.sin(theta_a_deg)
cos_b = math.cos(theta_b_deg)
sin_b = math.sin(theta_b_deg)
det = cos_a * sin_b - cos_b * sin_a
tension_a = (-load_kN * cos_b) / det
tension_b = (load_kN * cos_a) / det
print("Cable A, wrong:", tension_a, "kN")
print("Cable B, wrong:", tension_b, "kN")
print("These numbers used degrees inside cos and sin. They are not the lesson 04 result.")
