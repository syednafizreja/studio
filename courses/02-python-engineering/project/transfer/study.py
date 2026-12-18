# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Starter for the hanger transfer.

The Academy page does not run this file. You run it on your computer.
Loading, the table preview, and the accept-or-reject lines are already here.
You write member_report and save_stress_plot. Do not replace a blank with zero.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "python"))
import barbench as b

DATA = Path(__file__).resolve().parent / "hanger_bars.csv"
FIGURE = Path(__file__).resolve().parent / "samples" / "hanger_stress.png"
CLASSROOM_LIMIT_MPA = 250.0
REPRO = (
    "From courses/02-python-engineering run: "
    "python project/transfer/study.py "
    "and python -m pytest project/transfer/test_hanger.py"
)


def load_preview(path=DATA):
    """Read the file as text so a blank cell stays blank."""
    frame = pd.read_csv(path, dtype=str, keep_default_na=False)
    return frame


def member_report(row):
    """Return area_mm2, stress_mpa, and elongation_mm for one accepted row.

    Area in mm2 is width times depth.
    Stress in MPa is force in newtons divided by area in square metres, then divided by 1e6.
    Elongation in mm is that stress divided by Young's modulus, times length, in millimetres.
    Call this only for a complete row. A missing force is not zero.
    """
    raise NotImplementedError("Write area, stress, and elongation for this row.")


def label_stress_axes(axis):
    """Units, a zero baseline, and the course's steel classroom line."""
    axis.set_xlabel("Axial force (kN)")
    axis.set_ylabel("Axial stress (MPa)")
    axis.set_ylim(0.0, 280.0)
    axis.axhline(
        CLASSROOM_LIMIT_MPA,
        linestyle="--",
        label="classroom limit, 250 MPa, not a code check",
    )
    axis.legend()


def save_stress_plot(reports, path):
    """Plot force against stress for the accepted reports, then save the figure.

    Call label_stress_axes. Plot force_kN on the horizontal axis and stress_mpa on the vertical axis.
    Skip a report when accepted is False, or when force_kN or stress_mpa is missing.
    Keep the order of the reports you do plot. Do not draw a missing value as zero.
    """
    raise NotImplementedError("Save the labelled figure with Matplotlib.")


def combine(row, calculated):
    """Keep the row's identity beside the three numbers member_report returned."""
    report = {
        "name": row["name"],
        "material": row["material"],
        "length_m": row["length_m"],
        "width_mm": row["width_mm"],
        "depth_mm": row["depth_mm"],
        "force_kN": row["force_kN"],
        "young_GPa": row["young_GPa"],
        "accepted": True,
    }
    report.update(calculated)
    return report


def print_results(reports):
    print("name  force (kN)  area (mm2)  stress (MPa)  elongation (mm)")
    for report in reports:
        print(
            report["name"],
            report["force_kN"],
            report["area_mm2"],
            report["stress_mpa"],
            report["elongation_mm"],
        )


def main():
    preview = load_preview()
    rows = b.read_bars_csv(DATA)
    print("Transfer hanger study. Python is running on your computer. The Academy page does not run this file.")
    print("shape", tuple(preview.shape))
    print("columns", ", ".join(preview.columns))
    print(preview.to_string(index=False))
    complete = []
    for row in rows:
        kind, notes = b.classify_row(row)
        detail = ", ".join(notes)
        if kind == "complete":
            complete.append(row)
            print(f"{row['name']} complete.")
        elif kind == "partial":
            print(f"{row['name']} partial. {detail}. Left missing. Not replaced with zero.")
        else:
            print(f"{row['name']} rejected. {detail}. Not replaced with zero.")
    reports = []
    try:
        for row in complete:
            reports.append(combine(row, member_report(row)))
    except NotImplementedError:
        print("member_report is still an exercise. No stress values were calculated.")
        print(f"After you write member_report and save_stress_plot, this command saves {FIGURE}.")
        print(REPRO)
        return
    print_results(reports)
    try:
        FIGURE.parent.mkdir(parents=True, exist_ok=True)
        save_stress_plot(reports, FIGURE)
    except NotImplementedError:
        print("save_stress_plot is still an exercise. The figure was not written.")
        print(f"After you write save_stress_plot, this command saves {FIGURE}.")
        print(REPRO)
        return
    print(f"Wrote {FIGURE}")
    print(REPRO)


if __name__ == "__main__":
    main()
