# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Hand arithmetic for the Course 06 numbers. Standard library only."""

import math

length = math.sqrt(6.0 ** 2 + 4.0 ** 2)
if abs(length - math.sqrt(52.0)) > 1e-12:
    raise SystemExit("The member length is not sqrt(52).")

cosine, sine = math.cos(math.radians(90.0)), math.sin(math.radians(90.0))
rotated_y = sine * 4.0 + cosine * 0.0
if abs(rotated_y - 4.0) > 1e-12:
    raise SystemExit("The 90 degree rotation did not send (4, 0) to (0, 4).")

radius = (4.0 ** 2 + 2.0 ** 2) / (2.0 * 2.0)
if abs(radius - 5.0) > 1e-12:
    raise SystemExit("The arch radius is not 5 m.")

kappa = 8.0 * 2.0 / (8.0 ** 2)
if abs(kappa - 0.25) > 1e-12:
    raise SystemExit("The parabola crown curvature is not 0.25 per metre.")

# Weights 1/4, 1/2, 1/4 on y = 0, 4, 0.
bezier_y = 0.25 * 0.0 + 0.5 * 4.0 + 0.25 * 0.0
if abs(bezier_y - 2.0) > 1e-12:
    raise SystemExit("The Bezier height is not 2 m.")

crown = 1.2 * (1.0 - 0.0) * (1.0 - 0.0)
edge = 1.2 * (1.0 - (4.0 / 4.0) ** 2) * (1.0 - 0.0)
k1 = -2.0 * 1.2 / (4.0 ** 2)
k2 = -2.0 * 1.2 / (3.0 ** 2)
if abs(crown - 1.2) > 1e-12 or abs(edge) > 1e-12:
    raise SystemExit("The shell crown or boundary is wrong.")
if abs(k1 - (-0.15)) > 1e-12 or abs(k1 * k2 - 0.04) > 1e-12:
    raise SystemExit("The crown curvatures are wrong.")

nodes = (4 + 1) * (3 + 1)
triangles = 4 * 3 * 2
if nodes != 20 or triangles != 24:
    raise SystemExit("The coarse mesh count is wrong.")

print("length_m", length)
print("arch_radius_m", radius)
print("bezier_y_m", bezier_y)
print("shell_crown_m", crown)
print("coarse_nodes", nodes)
print("coarse_triangles", triangles)
print("These are geometric checks. They are not a structural analysis.")
