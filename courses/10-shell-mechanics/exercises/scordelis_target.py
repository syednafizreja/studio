"""Keep the normalisation target distinct from the deep-shell quote."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
from academy_shell.snapshot import SCORDELIS_DEEP, SCORDELIS_TARGET
print(f"target {SCORDELIS_TARGET:.4f}")
print(f"deep {SCORDELIS_DEEP:.4f}")
if SCORDELIS_TARGET == SCORDELIS_DEEP or SCORDELIS_TARGET != 0.3024:
    raise SystemExit("target check failed")
