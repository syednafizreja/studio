# MIT. Copyright 2026 Syed Nafiz Reja Hasib.

"""UDL samples and plane-stress cantilever tips."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import fem
snap = fem.snapshot()
print("udl_exact_m", snap["udl_quarter_exact_down_m"])
print("udl_1_m", snap["udl_quarter_1_down_m"])
print("udl_2_m", snap["udl_quarter_2_down_m"])
print("udl_4_m", snap["udl_quarter_4_down_m"])
print("cst_2_m", snap["cst_tip_2_down_m"])
print("cst_4_m", snap["cst_tip_4_down_m"])
print("cst_8_m", snap["cst_tip_8_down_m"])
print("A finer mesh does not turn the triangle into the beam formula.")
