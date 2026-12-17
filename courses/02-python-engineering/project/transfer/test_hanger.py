# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Checks for the hanger transfer. The page does not run pytest."""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(HERE))

import barbench as b
import study

DATA = HERE / "hanger_bars.csv"


def test_blank_and_non_positive_rows_stay_out():
    rows = b.read_bars_csv(DATA)
    found = {row["name"]: b.classify_row(row) for row in rows}
    assert found["H6"][0] == "partial"
    assert "force_kN" in found["H6"][1]
    assert found["H8"][0] == "partial"
    assert "young_GPa" in found["H8"][1]
    assert found["H7"][0] == "rejected"
    assert any("positive" in note for note in found["H7"][1])
    for name in ("H6", "H7", "H8"):
        joined = " ".join(found[name][1])
        assert "replaced with zero" not in joined


def test_stress_axes_name_units_and_start_at_zero():
    figure, axis = plt.subplots()
    study.label_stress_axes(axis)
    assert axis.get_xlabel() == "Axial force (kN)"
    assert axis.get_ylabel() == "Axial stress (MPa)"
    assert axis.get_ylim()[0] == 0.0
    labels = [text.get_text() for text in axis.get_legend().get_texts()]
    assert any("classroom limit" in label and "MPa" in label for label in labels)
    plt.close(figure)


def test_h1_hand_values_once_you_write_member_report():
    """Locks the hand values for H1. A tolerance is part of the check."""
    rows = b.read_bars_csv(DATA)
    hanger = next(row for row in rows if row["name"] == "H1")
    report = study.member_report(hanger)
    assert report["area_mm2"] == pytest.approx(432.0, abs=0.1)
    assert report["stress_mpa"] == pytest.approx(25.462963, abs=0.01)
    assert report["elongation_mm"] == pytest.approx(0.203704, abs=0.001)
