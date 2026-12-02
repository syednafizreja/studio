# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Complete pedagogical bar study. Not a finite-element model and not a research result."""

import importlib.metadata
import platform
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import optimize

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))
import barbench as b


def package_version(name: str) -> str:
    try:
        return importlib.metadata.version(name)
    except importlib.metadata.PackageNotFoundError:
        return "not installed"


def run(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = b.read_bars_csv()
    materials = b.read_materials_csv()
    joined = b.join_materials(rows, materials)
    if any(row["name"] == "T6" and row["force_kN"] is not None for row in joined):
        raise RuntimeError("the join invented a force for T6")
    study = b.study_rows(rows)
    b.write_result_csv(out_dir / "bar_results.csv", study["complete"])

    tie = b.worked_tie()
    forces_kN = np.array(b.LOAD_CASES_KN, dtype=float)
    stress_MPa = forces_kN * 1000.0 / tie["area_m2"] / 1.0e6
    loop = np.array(b.stresses_for_load_cases(tie["area_m2"], list(b.LOAD_CASES_KN)), dtype=float)
    if not np.allclose(stress_MPa, loop, rtol=0.0, atol=1e-9):
        raise RuntimeError("NumPy and the loop disagree")

    frame = pd.DataFrame(study["complete"])
    frame.to_csv(out_dir / "complete_bars.csv", index=False)
    means = frame.groupby("material", sort=False)["stress_mpa"].mean()

    def residual(force_n: float) -> float:
        return b.elongation_m(force_n, tie["length_m"], tie["area_m2"], tie["young_pa"]) - 0.0005

    root = optimize.brentq(residual, 0.0, 80_000.0, xtol=1e-10)
    closed = b.force_for_elongation_n(0.0005, tie["length_m"], tie["area_m2"], tie["young_pa"])
    if abs(root - closed) > 1e-6:
        raise RuntimeError("the root and the closed form disagree")

    figure, axis = plt.subplots(figsize=(5.2, 3.4))
    axis.plot(forces_kN, stress_MPa, marker="o", color="#22d3ee", label="T1, teaching model")
    axis.axhline(250.0, color="#c6b59a", linestyle="--", label="classroom limit, 250 MPa")
    axis.set_xlabel("Force (kN)")
    axis.set_ylabel("Stress (MPa)")
    axis.set_ylim(0.0, 280.0)
    axis.legend()
    figure.tight_layout()
    figure.savefig(out_dir / "tie_stress.png", dpi=200)
    figure.savefig(out_dir / "tie_stress.pdf")
    plt.close(figure)

    b.write_metadata(
        out_dir / "run_meta.json",
        {
            "model": "prismatic axial bar",
            "pedagogical": True,
            "course": "02-python-engineering",
            "input": "data/bars.csv",
            "python": platform.python_version(),
            "numpy": package_version("numpy"),
            "scipy": package_version("scipy"),
            "pandas": package_version("pandas"),
            "matplotlib": package_version("matplotlib"),
            "complete": [item["name"] for item in study["complete"]],
            "partial": [item["name"] for item in study["partial"]],
            "rejected": [item["name"] for item in study["rejected"]],
            "root_kN": root / 1000.0,
            "closed_form_kN": closed / 1000.0,
            "mean_stress_MPa": {key: float(value) for key, value in means.items()},
            "note": "Not a finite-element model and not a research-repository result.",
        },
    )
    print("root_kN", b.format_number(root / 1000.0, 3))
    print("mean_steel", b.format_number(float(means["steel"]), 2))
    print("wrote", out_dir)


def main() -> None:
    destination = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "samples"
    run(destination)


if __name__ == "__main__":
    main()
