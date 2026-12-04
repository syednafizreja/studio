"""Coverage table: not a 95 percent claim, and not free of false-safe rows."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from academy_opt.classroom import accepts_classroom_calibration, coverage_report


def main() -> None:
    report = coverage_report()
    if abs(report["coverage"] - 0.95) < 1e-9:
        raise SystemExit("this table must not be reported as exact 95 percent coverage")
    if report["false_safe_count"] < 1:
        raise SystemExit("the table should contain a false-safe row")
    if accepts_classroom_calibration(report["coverage"], 0.95, samples=20):
        raise SystemExit("20 rows must fail the classroom calibration gate")
    print(
        f"coverage {report['coverage']:.4f} false_safe {report['false_safe_count']:.0f}"
    )


if __name__ == "__main__":
    main()
