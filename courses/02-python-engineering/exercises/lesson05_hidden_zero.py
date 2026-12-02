# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# This file is wrong on purpose. Do not copy the except block into a calculation.

def stress_or_zero(force_n, area_m2):
    try:
        return force_n / area_m2
    except ZeroDivisionError:
        return 0.0


print(stress_or_zero(25000.0, 0.0))
