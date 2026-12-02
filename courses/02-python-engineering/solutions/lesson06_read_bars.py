# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Read the bar table, calculate the complete rows, and save a result plus metadata."""

import argparse
import platform
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import barbench as b


def run(out_dir: Path) -> None:
    rows = b.read_bars_csv()
    materials = b.read_materials_csv()
    joined = b.join_materials(rows, materials)
    if any(row["name"] == "T6" and row["force_kN"] is not None for row in joined):
        raise RuntimeError("the join invented a force for T6")
    study = b.study_rows(rows)
    b.write_result_csv(out_dir / "bar_results.csv", study["complete"])
    b.write_metadata(
        out_dir / "run_meta.json",
        {
            "model": "prismatic axial bar",
            "pedagogical": True,
            "course": "02-python-engineering",
            "input": "data/bars.csv",
            "python": platform.python_version(),
            "complete": [item["name"] for item in study["complete"]],
            "partial": [item["name"] for item in study["partial"]],
            "rejected": [item["name"] for item in study["rejected"]],
            "note": "Not a finite-element model and not a research-repository result.",
        },
    )
    print("wrote", out_dir / "bar_results.csv")
    print("complete", len(study["complete"]))


def main() -> None:
    parser = argparse.ArgumentParser(description="Write the lesson 06 result files.")
    parser.add_argument("out_dir", nargs="?", default="samples")
    args = parser.parse_args()
    out = Path(args.out_dir)
    if not out.is_absolute():
        out = Path(__file__).resolve().parents[1] / out
    run(out)


if __name__ == "__main__":
    main()
