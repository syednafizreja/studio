"""Two anchors at 5 percent. The geometric mean is not 5 percent."""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import rayleigh_coefficients, rayleigh_ratio, shear_frequencies

omega = shear_frequencies()
alpha, beta = rayleigh_coefficients(0.05, omega[0], omega[1])
mid = math.sqrt(omega[0] * omega[1])
print(f"alpha {alpha:.8f}")
print(f"beta {beta:.8f}")
print(f"zeta_mid {rayleigh_ratio(mid, alpha, beta):.6f}")
for value in omega:
    if abs(rayleigh_ratio(value, alpha, beta) - 0.05) > 1e-12:
        raise SystemExit("anchor damping is not 0.05")
gap = abs(rayleigh_ratio(mid, alpha, beta) - 0.05)
if not 1e-3 < gap < 0.02:
    raise SystemExit("geometric-mean gap is unexpected")
