"""Axial bar closed form. Units are newtons, metres, and pascals."""


def extension(force_n, length_m, modulus_pa, area_m2):
    return force_n * length_m / (modulus_pa * area_m2)


def stress(force_n, area_m2):
    return force_n / area_m2


def stiffness(modulus_pa, area_m2, length_m):
    value = modulus_pa * area_m2 / length_m
    return [[value, -value], [-value, value]]
