"""Educational shell project. Prints the teaching set and does not rerun research."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import snapshot
values = snapshot()
print("question: how does curvature, membrane force, and a stated imperfection change a teaching shell number?")
print("geometry: parametric cylinder R = 4 m, plus a two-bar arch that is not that cylinder")
print("form_found: no for the cylinder; yes for the tripod and the cable, with residuals printed")
print(f"mean_1_per_m {values['cyl_mean_1_per_m']:.6f}")
print(f"tripod_z_m {values['tripod_z_m']:.6f}")
print(f"tripod_residual_n {values['tripod_residual_n']:.3e}")
print(f"hoop_n_per_m {values['hoop_n_per_m']:.1f}")
print(f"cantilever_tip_m {values['cantilever_tip_m']:.6f}")
print(f"plate_ncr {values['plate_ncr_n_per_m']:.6f}")
print(f"zoelly_pa {values['zoelly_pa']:.6f}")
print(f"arch_peak_n {values['arch_peak_n']:.6f}")
print(f"arch_imperfect_peak_n {values['arch_imperfect_peak_n']:.6f}")
print(f"scordelis_target {values['scordelis_target']:.4f}")
print("solver: not launched by this script")
print("limitation: no experiment, no ShellForm reproduction, no ribs factors")
if values["arch_peak_n"] <= values["arch_imperfect_peak_n"]:
    raise SystemExit("project check failed")
