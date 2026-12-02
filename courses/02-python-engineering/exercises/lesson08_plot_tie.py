# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Save two figures of the same tie. One axis starts at zero. The other does not."""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b


def build(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    tie = b.worked_tie()
    forces_kN = np.array(b.LOAD_CASES_KN, dtype=float)
    stress_MPa = forces_kN * 1000.0 / tie["area_m2"] / 1.0e6
    elongation_mm = stress_MPa * 1.0e6 / tie["young_pa"] * tie["length_m"] * 1000.0
    root = b.force_root_n(0.0005, tie["length_m"], tie["area_m2"], tie["young_pa"])
    widths = [step["width"] for step in root["steps"]]

    figure, axes = plt.subplots(1, 2, figsize=(8.0, 3.4))
    axes[0].plot(forces_kN, stress_MPa, marker="o", color="#22d3ee", label="T1 stress")
    axes[0].axhline(250.0, color="#c6b59a", linestyle="--", label="classroom limit, 250 MPa")
    axes[0].set_xlabel("Force (kN)")
    axes[0].set_ylabel("Stress (MPa)")
    axes[0].set_ylim(0.0, 280.0)
    axes[0].legend()
    axes[1].plot(forces_kN, elongation_mm, marker="o", color="#ecebe8", label="T1 elongation")
    axes[1].set_xlabel("Force (kN)")
    axes[1].set_ylabel("Elongation (mm)")
    axes[1].set_ylim(0.0, None)
    axes[1].legend()
    figure.tight_layout()
    figure.savefig(out_dir / "tie_response.png", dpi=200)
    figure.savefig(out_dir / "tie_response.pdf")
    plt.close(figure)

    zoomed, axis = plt.subplots(figsize=(4.2, 3.2))
    axis.plot(forces_kN, stress_MPa, marker="o", color="#22d3ee")
    axis.set_xlabel("Force (kN)")
    axis.set_ylabel("Stress (MPa)")
    axis.set_ylim(30.0, 40.0)
    zoomed.tight_layout()
    zoomed.savefig(out_dir / "tie_response_zoomed.png", dpi=200)
    plt.close(zoomed)

    history, error_axis = plt.subplots(figsize=(4.2, 3.2))
    error_axis.plot(range(1, len(widths) + 1), widths, marker="o", color="#22d3ee")
    error_axis.set_xlabel("Bisection step")
    error_axis.set_ylabel("Interval width (N)")
    history.tight_layout()
    history.savefig(out_dir / "bisection_width.png", dpi=200)
    plt.close(history)

    bins, hist_axis = plt.subplots(figsize=(4.2, 3.2))
    hist_axis.hist(stress_MPa, bins=6, color="#9aa3ab")
    hist_axis.set_xlabel("Stress (MPa)")
    hist_axis.set_ylabel("Count of the six load cases")
    bins.tight_layout()
    bins.savefig(out_dir / "tie_hist.png", dpi=200)
    plt.close(bins)
    print("wrote figures in", out_dir)
    print("The zoomed axis starts at 30 MPa. Do not use it to judge how large the stress is.")


def main() -> None:
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parents[1] / "samples"
    build(destination)


if __name__ == "__main__":
    main()
