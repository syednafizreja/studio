"""Classroom manuscript beam. Same teaching case as Course 14."""

LOAD_N_PER_M = 12000.0
SPAN_M = 8.0
MODULUS_PA = 210e9
INERTIA_M4 = 0.0002
DEPTH_M = 0.3


def reaction_n(load=LOAD_N_PER_M, span=SPAN_M):
    return load * span / 2.0


def moment_nm(load=LOAD_N_PER_M, span=SPAN_M):
    return load * span * span / 8.0


def stress_pa(load=LOAD_N_PER_M, span=SPAN_M, depth=DEPTH_M, inertia=INERTIA_M4):
    return moment_nm(load, span) * (depth / 2.0) / inertia


def deflection_m(load=LOAD_N_PER_M, span=SPAN_M, modulus=MODULUS_PA, inertia=INERTIA_M4):
    return 5.0 * load * span ** 4 / (384.0 * modulus * inertia)


def snapshot():
    stress = stress_pa()
    return {
        "reaction_N": reaction_n(),
        "moment_Nm": moment_nm(),
        "stress_MPa": stress / 1e6,
        "deflection_m": deflection_m(),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(snapshot()))
