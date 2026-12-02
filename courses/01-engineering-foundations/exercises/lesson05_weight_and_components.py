# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Lesson 05. Type this yourself, then compare with this file.
# This course takes g as 9.81 m/s^2. That is an assumption, not a measurement.

import math

mass_kg = 50
g_m_s2 = 9.81
weight_N = mass_kg * g_m_s2
print("Weight:", weight_N, "N")

length_mm = 2400
length_m = length_mm / 1000
print("Length:", length_m, "m")

force_kN = 10
theta_deg = 30
theta_rad = math.radians(theta_deg)
horizontal_kN = force_kN * math.cos(theta_rad)
vertical_kN = force_kN * math.sin(theta_rad)
print("Fx:", horizontal_kN, "kN")
print("Fy:", vertical_kN, "kN")

forces_kN = [10, 4.5, 2]
total_kN = 0
for force in forces_kN:
    total_kN = total_kN + force
print("Total:", total_kN, "kN")

if abs(horizontal_kN) < 1e-9:
    print("No horizontal part")
else:
    print("Horizontal part:", horizontal_kN, "kN")
