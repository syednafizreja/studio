"""Static two-storey solution."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_dyn.mdof import static_response

response = static_response()
print(f"floor_m {response['floor_m']:.6f}")
print(f"roof_m {response['roof_m']:.6f}")
if abs(response["floor_m"] - 0.002) > 1e-12 or abs(response["roof_m"] - 0.003) > 1e-12:
    raise SystemExit("static shear solution failed")
