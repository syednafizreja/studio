"""Run the beam experiment and write the four output files."""

from __future__ import annotations

import json
import logging
from pathlib import Path

from academy_repro.config import BeamConfig, canonical_json, load_config
from academy_repro.model import (
    midspan_deflection_closed_m,
    midspan_moment_N_m,
    midspan_stress_Pa,
    reactions_N,
)
from academy_repro.provenance import build_manifest, experiment_id, file_sha256, manifest_text, source_state
from academy_repro.reporting import render_report
from academy_repro.sampling import iter_samples
from academy_repro.validation import invariant_report

LOG = logging.getLogger("academy_repro")


def _mean(values: list[float]) -> float:
    return sum(values) / len(values)


def _sample_std(values: list[float]) -> float:
    mean = _mean(values)
    if len(values) < 2:
        return 0.0
    var = sum((item - mean) ** 2 for item in values) / (len(values) - 1)
    return var**0.5


def scientific_result(config: BeamConfig) -> dict:
    samples = list(iter_samples(config, midspan_deflection_closed_m))
    deflections = [item.midspan_deflection_down_m for item in samples]
    left, right = reactions_N(config.span_m, config.load_N_per_m)
    return {
        "experiment_id": experiment_id(config),
        "model": "simply-supported-euler-bernoulli-udl",
        "units": "SI",
        "assumptions": [
            "linear elastic Euler-Bernoulli beam",
            "uniform load downward",
            "self-weight omitted",
            "shear deformation omitted",
            "neutral axis at mid-depth",
            "second moment is an input",
            "not a design-code check",
            "not a validated structure",
        ],
        "inputs": config.scientific(),
        "reactions_N": {"left": left, "right": right},
        "midspan_moment_N_m": midspan_moment_N_m(config.span_m, config.load_N_per_m),
        "midspan_bending_stress_Pa": midspan_stress_Pa(config),
        "midspan_deflection_down_m": midspan_deflection_closed_m(config),
        "invariants": invariant_report(config),
        "seed": config.seed,
        "sample_count": config.sample_count,
        "generator": "lcg-1664525-box-muller",
        "deflection_sample_mean_m": _mean(deflections),
        "deflection_sample_std_m": _sample_std(deflections),
        "samples": [
            {
                "index": item.index,
                "load_factor": item.load_factor,
                "modulus_factor": item.modulus_factor,
                "load_N_per_m": item.load_N_per_m,
                "elastic_modulus_Pa": item.elastic_modulus_Pa,
                "midspan_deflection_down_m": item.midspan_deflection_down_m,
            }
            for item in samples
        ],
    }


def samples_csv(result: dict) -> str:
    lines = [
        "index,load_factor,modulus_factor,load_N_per_m,elastic_modulus_Pa,midspan_deflection_down_m"
    ]
    for item in result["samples"]:
        lines.append(
            ",".join(
                [
                    str(item["index"]),
                    f"{item['load_factor']:.12e}",
                    f"{item['modulus_factor']:.12e}",
                    f"{item['load_N_per_m']:.12e}",
                    f"{item['elastic_modulus_Pa']:.12e}",
                    f"{item['midspan_deflection_down_m']:.12e}",
                ]
            )
        )
    return "\n".join(lines) + "\n"


def result_text(result: dict) -> str:
    public = {key: value for key, value in result.items() if key != "samples"}
    return json.dumps(public, sort_keys=True, indent=2) + "\n"


def execute(
    config_path: Path,
    outdir: Path,
    repo_root: Path,
    entry_point: str | None = None,
) -> dict:
    """Write results, samples, the report, and the manifest. Return the manifest.

    The source revision is read before the output files exist, so a run that
    writes inside the repository does not mark itself dirty.
    """
    LOG.info("loading %s", config_path.name)
    config = load_config(config_path)
    observed = source_state(repo_root)
    LOG.info("experiment %s", experiment_id(config)[:12])
    result = scientific_result(config)
    outdir.mkdir(parents=True, exist_ok=True)
    results_path = outdir / "results.json"
    samples_path = outdir / "samples.csv"
    report_path = outdir / "REPORT.md"
    manifest_path = outdir / "MANIFEST.json"
    results_path.write_text(result_text(result), encoding="utf-8", newline="\n")
    samples_path.write_text(samples_csv(result), encoding="utf-8", newline="\n")
    report_path.write_text(
        render_report(
            config,
            result["deflection_sample_mean_m"],
            result["deflection_sample_std_m"],
        ),
        encoding="utf-8",
        newline="\n",
    )
    digests = {
        "results.json": file_sha256(results_path),
        "samples.csv": file_sha256(samples_path),
        "REPORT.md": file_sha256(report_path),
    }
    manifest = build_manifest(
        config,
        config_path.name,
        file_sha256(config_path),
        digests,
        repo_root,
        entry_point or "academy_repro.experiment.execute",
        source=observed,
    )
    manifest_path.write_text(manifest_text(manifest), encoding="utf-8", newline="\n")
    LOG.info("wrote %s", outdir.name)
    return manifest


def canonical_config_text(config: BeamConfig) -> str:
    return canonical_json(config)
