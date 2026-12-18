# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Checks for the hanger transfer. The page does not run pytest."""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pytest
from matplotlib.figure import Figure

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
    assert axis.get_ylim() == (0.0, 280.0)
    labels = [text.get_text() for text in axis.get_legend().get_texts()]
    assert any("classroom limit" in label and "MPa" in label for label in labels)
    plt.close(figure)


def test_h1_hand_values_once_you_write_member_report():
    """Learner test. Fails until member_report exists. Locks H1 with a tolerance."""
    rows = b.read_bars_csv(DATA)
    hanger = next(row for row in rows if row["name"] == "H1")
    report = study.member_report(hanger)
    assert report["area_mm2"] == pytest.approx(432.0, abs=0.1)
    assert report["stress_mpa"] == pytest.approx(25.462963, abs=0.01)
    assert report["elongation_mm"] == pytest.approx(0.203704, abs=0.001)


def test_main_stops_when_the_calculation_is_still_an_exercise(capsys, monkeypatch, tmp_path):
    figure = tmp_path / "hanger_stress.png"
    monkeypatch.setattr(study, "FIGURE", figure)
    study.main()
    out = capsys.readouterr().out
    assert "member_report is still an exercise" in out
    assert "No stress values were calculated" in out
    assert "H6" in out and "partial" in out
    assert "H7" in out and "rejected" in out
    assert "Not replaced with zero" in out
    assert "stress_mpa" not in out
    assert figure.exists() is False


def test_main_sends_complete_rows_to_the_calculation_and_the_plot(capsys, monkeypatch, tmp_path):
    figure = tmp_path / "hanger_stress.png"
    seen = []
    plotted = {}

    def fake_report(row):
        seen.append(row["name"])
        return {"area_mm2": 1.0, "stress_mpa": 2.0, "elongation_mm": 3.0}

    def fake_plot(reports, path):
        plotted["names"] = [report["name"] for report in reports]
        plotted["path"] = path
        plotted["forces"] = [report["force_kN"] for report in reports]

    monkeypatch.setattr(study, "FIGURE", figure)
    monkeypatch.setattr(study, "member_report", fake_report)
    monkeypatch.setattr(study, "save_stress_plot", fake_plot)
    study.main()
    out = capsys.readouterr().out
    assert seen == ["H1", "H2", "H3", "H4", "H5"]
    assert plotted["names"] == ["H1", "H2", "H3", "H4", "H5"]
    assert plotted["path"] == figure
    assert None not in plotted["forces"]
    assert "H1" in out and "force (kN)" in out
    assert f"Wrote {figure}" in out


def test_main_prints_results_then_stops_if_the_plot_is_still_an_exercise(capsys, monkeypatch, tmp_path):
    figure = tmp_path / "hanger_stress.png"

    def fake_report(row):
        return {"area_mm2": 10.0, "stress_mpa": 20.0, "elongation_mm": 0.1}

    monkeypatch.setattr(study, "FIGURE", figure)
    monkeypatch.setattr(study, "member_report", fake_report)
    study.main()
    out = capsys.readouterr().out
    assert "save_stress_plot is still an exercise" in out
    assert "The figure was not written" in out
    assert "H1" in out and "20.0" in out
    assert figure.exists() is False


def test_save_stress_plot_once_you_write_it(tmp_path, monkeypatch):
    """Learner test. Fails until save_stress_plot writes the figure."""
    path = tmp_path / "hanger_stress.png"
    reports = [
        {"name": "H1", "force_kN": 11.0, "stress_mpa": 25.0, "accepted": True},
        {"name": "H2", "force_kN": 18.0, "stress_mpa": 46.0, "accepted": True},
        {"name": "H6", "force_kN": None, "stress_mpa": None, "accepted": False},
        {"name": "H7", "force_kN": 8.0, "stress_mpa": 0.0, "accepted": False},
    ]
    captured = {}
    original = Figure.savefig

    def savefig(self, *args, **kwargs):
        axis = self.axes[0]
        captured["xlabel"] = axis.get_xlabel()
        captured["ylabel"] = axis.get_ylabel()
        captured["bottom"] = axis.get_ylim()[0]
        captured["top"] = axis.get_ylim()[1]
        legend = axis.get_legend()
        captured["legend"] = [text.get_text() for text in legend.get_texts()] if legend else []
        captured["points"] = []
        for line in axis.lines:
            ys = [float(value) for value in line.get_ydata()]
            if ys and all(abs(value - 250.0) < 1e-6 for value in ys):
                continue
            captured["points"].extend((float(x), y) for x, y in zip(line.get_xdata(), ys))
        return original(self, *args, **kwargs)

    monkeypatch.setattr(Figure, "savefig", savefig)
    study.save_stress_plot(reports, path)
    assert path.is_file()
    assert path.stat().st_size > 100
    assert path.read_bytes().startswith(b"\x89PNG")
    assert "kN" in captured["xlabel"]
    assert "MPa" in captured["ylabel"]
    assert captured["bottom"] == 0.0
    assert captured["top"] >= 250.0
    assert any("classroom limit" in label and "MPa" in label for label in captured["legend"])
    assert len(captured["points"]) == 2
    assert captured["points"][0] == pytest.approx((11.0, 25.0))
    assert captured["points"][1] == pytest.approx((18.0, 46.0))
