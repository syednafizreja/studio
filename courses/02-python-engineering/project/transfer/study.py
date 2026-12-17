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
CLASSROOM_LIMIT_MPA = 250.0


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
    axis.set_ylim(bottom=0.0)
    axis.axhline(
        CLASSROOM_LIMIT_MPA,
        linestyle="--",
        label="classroom limit, 250 MPa, not a code check",
    )
    axis.legend()


def save_stress_plot(reports, path):
    """Plot the stresses you calculated. Do not plot a rejected or partial row.

    Call label_stress_axes, plot force against stress, and save the figure.
    """
    raise NotImplementedError("Save the labelled figure with Matplotlib.")


def main():
    preview = load_preview()
    rows = b.read_bars_csv(DATA)
    print("Transfer hanger study. Python is running on your computer. The Academy page does not run this file.")
    print("shape", tuple(preview.shape))
    print("columns", ", ".join(preview.columns))
    print(preview.to_string(index=False))
    for row in rows:
        kind, notes = b.classify_row(row)
        detail = ", ".join(notes)
        if kind == "complete":
            print(f"{row['name']} complete. Write member_report before using this row as a result.")
        elif kind == "partial":
            print(f"{row['name']} partial. {detail}. Left missing. Not replaced with zero.")
        else:
            print(f"{row['name']} rejected. {detail}. Not replaced with zero.")
    print("Next: write member_report and save_stress_plot.")
    print("Then, from courses/02-python-engineering, run: python -m pytest project/transfer/test_hanger.py")


if __name__ == "__main__":
    main()
