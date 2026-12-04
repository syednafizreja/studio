"""Run the classroom experiment into a temporary directory and print the stable fields.

python -I hides the package, so this file inserts python/ on sys.path.
The clock in the manifest is printed and is not treated as a scientific result.
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_repro.experiment import execute  # noqa: E402


def main() -> None:
    config = ROOT / "data" / "beam.json"
    with tempfile.TemporaryDirectory(prefix="academy-repro-") as folder:
        manifest = execute(config, Path(folder), ROOT)
    scientific = (
        "experiment_id",
        "configuration_sha256",
        "random_seed",
        "sample_count",
        "generator",
    )
    for key in scientific:
        print(f"{key} {manifest[key]}")
    print("output_files " + " ".join(sorted(manifest["output_sha256"])))
    print("started_utc " + manifest["run"]["started_utc"])
    blob = str(manifest)
    for banned in ("super-secret", "USERPROFILE", "ACADEMY_REPRO_TOKEN"):
        if banned in blob:
            raise SystemExit(f"manifest contains {banned}")


if __name__ == "__main__":
    main()
