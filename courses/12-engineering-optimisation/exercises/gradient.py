"""One gradient step on the teaching quadratic."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_opt.classroom import gradient_step


def main() -> None:
    landed = gradient_step()
    if abs(landed - 0.22) > 1e-12:
        raise SystemExit(f"step landed at {landed}")
    print(f"gradient_step_x {landed:.6f}")


if __name__ == "__main__":
    main()
