"""Behaviour tests for the classroom beam experiment.

Analytical expectations are written here from equilibrium and from the
integrated curvature 5 w L^4 / (384 EI). They are not imported from the
function under test. The fraction 8/525 m is that closed form for the
classroom numbers, checked with exact rational arithmetic.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

import pytest

from academy_repro.cli import command_text
from academy_repro.config import CLASSROOM, ConfigError, canonical_json, classroom, load_config, validate
from academy_repro.experiment import execute, result_text, scientific_result
from academy_repro.model import (
    ModelError,
    equilibrium_residual_N,
    midspan_deflection_closed_m,
    midspan_deflection_integrated_m,
    midspan_moment_N_m,
    midspan_stress_Pa,
    moment_N_m,
    reactions_N,
)
from academy_repro.provenance import build_manifest, experiment_id, file_sha256, manifest_text, sha256_text
from academy_repro.sampling import iter_samples

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "beam.json"
PYTHON = ROOT / "python"


def _hand_deflection_m() -> Fraction:
    load = Fraction(12000)
    span = Fraction(8)
    modulus = Fraction(210_000_000_000)
    inertia = Fraction(2, 10_000)
    return 5 * load * span**4 / (384 * modulus * inertia)


def test_hand_deflection_is_eight_over_525():
    assert _hand_deflection_m() == Fraction(8, 525)


def test_reactions_and_moment_match_equilibrium():
    span = 8.0
    load = 12000.0
    left, right = reactions_N(span, load)
    assert left == 48000.0
    assert right == 48000.0
    assert equilibrium_residual_N(span, load) == 0.0
    assert midspan_moment_N_m(span, load) == 96000.0
    assert moment_N_m(span, load, 0.0) == 0.0
    assert moment_N_m(span, load, span) == 0.0
    assert moment_N_m(span, load, 2.0) == moment_N_m(span, load, 6.0)


def test_stress_uses_mid_depth_and_the_given_inertia():
    config = classroom()
    expected = 96000.0 * 0.15 / 0.0002
    assert expected == 72_000_000.0
    assert midspan_stress_Pa(config) == expected


def test_closed_deflection_matches_the_rational_result():
    got = midspan_deflection_closed_m(classroom())
    expected = float(Fraction(8, 525))
    assert abs(got - expected) / expected < 1e-12


def test_integrator_is_close_to_the_rational_result_and_not_a_copy_of_the_text():
    integrated = midspan_deflection_integrated_m(classroom(), panels=800)
    expected = float(Fraction(8, 525))
    assert abs(integrated - expected) < 1e-6
    assert integrated != midspan_deflection_closed_m(classroom())


def test_doubling_modulus_halves_deflection_and_doubling_load_doubles_moment():
    base = classroom()
    stiff = validate({**CLASSROOM, "elastic_modulus_Pa": CLASSROOM["elastic_modulus_Pa"] * 2})
    heavy = validate({**CLASSROOM, "load_N_per_m": CLASSROOM["load_N_per_m"] * 2})
    assert abs(midspan_deflection_closed_m(stiff) * 2 - midspan_deflection_closed_m(base)) < 1e-12
    assert midspan_moment_N_m(heavy.span_m, heavy.load_N_per_m) == 2 * midspan_moment_N_m(
        base.span_m, base.load_N_per_m
    )


def test_invalid_units_and_values_are_refused():
    with pytest.raises(ConfigError) as units:
        validate({**CLASSROOM, "units": "mm"})
    assert units.value.field == "units"
    with pytest.raises(ConfigError) as span:
        validate({**CLASSROOM, "span_m": -8})
    assert span.value.field == "span_m"
    with pytest.raises(ConfigError) as modulus:
        validate({**CLASSROOM, "elastic_modulus_Pa": 210})
    assert modulus.value.field == "elastic_modulus_Pa"
    with pytest.raises(ConfigError):
        validate({**CLASSROOM, "surprise": 1})


def test_same_seed_repeats_and_a_different_seed_changes_the_first_load():
    config = classroom()
    first = list(iter_samples(config, midspan_deflection_closed_m))
    second = list(iter_samples(config, midspan_deflection_closed_m))
    assert [item.load_N_per_m for item in first] == [item.load_N_per_m for item in second]
    other = validate({**CLASSROOM, "seed": config.seed + 1})
    moved = list(iter_samples(other, midspan_deflection_closed_m))
    assert moved[0].load_N_per_m != first[0].load_N_per_m


def test_canonical_result_is_stable_and_whitespace_does_not_change_the_experiment_id(tmp_path: Path):
    config = load_config(DATA)
    raw = DATA.read_text(encoding="utf-8")
    spaced = tmp_path / "spaced.json"
    spaced.write_text(json.dumps(json.loads(raw), indent=4), encoding="utf-8")
    assert experiment_id(load_config(spaced)) == experiment_id(config)
    assert file_sha256(spaced) != file_sha256(DATA)
    assert result_text(scientific_result(config)) == result_text(scientific_result(config))


def test_manifest_records_the_contract_and_drops_the_clock_from_the_identifier(tmp_path: Path):
    out_a = tmp_path / "a"
    out_b = tmp_path / "b"
    sentinel = "super-secret-token-value"
    home = os.environ.get("USERPROFILE") or os.environ.get("HOME") or ""
    os.environ["ACADEMY_REPRO_TOKEN"] = sentinel
    try:
        first = execute(DATA, out_a, ROOT)
        second = execute(DATA, out_b, ROOT)
    finally:
        os.environ.pop("ACADEMY_REPRO_TOKEN", None)
    text = manifest_text(first)
    assert sentinel not in text
    if home:
        assert home not in text
    assert "USERPROFILE" not in text
    for key in (
        "experiment_id",
        "configuration_sha256",
        "input_sha256",
        "source_revision",
        "python_version",
        "dependencies",
        "entry_point",
        "random_seed",
        "output_sha256",
        "run",
    ):
        assert key in first
    assert first["random_seed"] == 14
    assert first["input_sha256"]["beam.json"] == file_sha256(DATA)
    assert first["experiment_id"] == sha256_text(canonical_json(classroom()))
    assert first["run"]["started_utc"] != second["run"]["started_utc"]
    left = {key: value for key, value in first.items() if key != "run"}
    right = {key: value for key, value in second.items() if key != "run"}
    assert left == right
    assert (out_a / "results.json").read_bytes() == (out_b / "results.json").read_bytes()
    assert (out_a / "samples.csv").read_bytes() == (out_b / "samples.csv").read_bytes()
    assert (out_a / "REPORT.md").read_bytes() == (out_b / "REPORT.md").read_bytes()
    assert b"started_utc" not in (out_a / "results.json").read_bytes()


def test_cli_writes_outputs_and_rejects_a_bad_file(tmp_path: Path):
    out = tmp_path / "out"
    ran = subprocess.run(
        [sys.executable, "-I", str(PYTHON / "run_cli.py"), "--config", str(DATA), "--outdir", str(out), "--repo-root", str(ROOT)],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ran.returncode == 0, ran.stderr
    for name in ("results.json", "samples.csv", "REPORT.md", "MANIFEST.json"):
        assert (out / name).is_file()
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({**CLASSROOM, "span_m": -1}), encoding="utf-8")
    failed = subprocess.run(
        [sys.executable, "-I", str(PYTHON / "run_cli.py"), "--config", str(bad), "--outdir", str(tmp_path / "nope")],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert failed.returncode == 2
    assert "span_m" in failed.stderr
    assert not (tmp_path / "nope" / "results.json").exists()
    manifest = json.loads((out / "MANIFEST.json").read_text(encoding="utf-8"))
    assert str(tmp_path) not in json.dumps(manifest)
    assert manifest["entry_point"] == command_text(DATA, out, ROOT)


def test_manifest_builder_does_not_embed_a_secret(tmp_path: Path):
    secret = "do-not-record-this-token"
    os.environ["ACADEMY_REPRO_TOKEN"] = secret
    try:
        manifest = build_manifest(
            classroom(),
            "beam.json",
            "abc",
            {"results.json": "def"},
            ROOT,
            "python -m academy_repro --config data/beam.json --outdir project/run",
            started_utc="2026-01-01T00:00:00Z",
        )
    finally:
        os.environ.pop("ACADEMY_REPRO_TOKEN", None)
    text = manifest_text(manifest)
    assert secret not in text
    assert manifest["run"]["started_utc"] == "2026-01-01T00:00:00Z"
    assert manifest["experiment_id"] != sha256_text(text)


def test_non_integral_seed_and_sample_count_are_refused():
    with pytest.raises(ConfigError) as seed:
        validate({**CLASSROOM, "seed": 14.9})
    assert seed.value.field == "seed"
    with pytest.raises(ConfigError) as count:
        validate({**CLASSROOM, "sample_count": 24.5})
    assert count.value.field == "sample_count"
    with pytest.raises(ConfigError) as flag:
        validate({**CLASSROOM, "seed": True})
    assert flag.value.field == "seed"


def test_a_changed_load_moves_the_input_hash_and_the_identifier(tmp_path: Path):
    edited = tmp_path / "beam.json"
    raw = json.loads(DATA.read_text(encoding="utf-8"))
    raw["load_N_per_m"] = 13000
    edited.write_text(json.dumps(raw), encoding="utf-8")
    changed = load_config(edited)
    assert file_sha256(edited) != file_sha256(DATA)
    assert experiment_id(changed) != experiment_id(classroom())
    assert midspan_moment_N_m(changed.span_m, changed.load_N_per_m) == 104000.0


def test_integrator_rejects_an_odd_panel_count_and_sagging_curvature_is_negative():
    with pytest.raises(ModelError):
        midspan_deflection_integrated_m(classroom(), panels=3)
    curvature = -96000.0 / (2.1e11 * 0.0002)
    assert curvature < 0
    assert midspan_deflection_closed_m(classroom()) > 0


def test_documented_command_text_hides_an_outside_directory(tmp_path: Path):
    documented = command_text(DATA, ROOT / "project" / "run", ROOT)
    assert documented == "python -I python/run_cli.py --config data/beam.json --outdir project/run"
    outside = tmp_path / "course14-audit-out"
    shown = command_text(DATA, outside, ROOT)
    assert outside.name in shown
    assert str(tmp_path) not in shown


def _source_repo(folder: Path) -> Path:
    repo = folder / "repo"
    repo.mkdir()
    subprocess.run(["git", "init"], cwd=repo, check=True, capture_output=True, text=True)
    subprocess.run(["git", "config", "core.autocrlf", "false"], cwd=repo, check=True, capture_output=True, text=True)
    (repo / "note.txt").write_text("source\n", encoding="utf-8", newline="\n")
    subprocess.run(["git", "add", "note.txt"], cwd=repo, check=True, capture_output=True, text=True)
    subprocess.run(
        ["git", "-c", "user.name=Course Audit", "-c", "user.email=audit@example.com", "commit", "-m", "source"],
        cwd=repo,
        check=True,
        capture_output=True,
        text=True,
    )
    return repo


def test_output_files_do_not_mark_a_clean_source_tree(tmp_path: Path):
    repo = _source_repo(tmp_path)
    out = repo / "project" / "run"
    manifest = execute(DATA, out, repo, "python -I python/run_cli.py --config data/beam.json --outdir project/run")
    assert manifest["worktree_dirty"] is False
    assert len(manifest["source_revision"]) == 40
    text = manifest_text(manifest)
    assert str(tmp_path) not in text
    later = subprocess.run(
        ["git", "-C", str(repo), "status", "--porcelain"],
        check=True,
        capture_output=True,
        text=True,
    )
    assert "project" in later.stdout.replace("\\", "/")


def test_an_existing_untracked_file_stays_dirty_and_its_name_is_omitted(tmp_path: Path):
    repo = _source_repo(tmp_path)
    (repo / "scratch.txt").write_text("scratch\n", encoding="utf-8", newline="\n")
    manifest = execute(DATA, repo / "out", repo)
    assert manifest["worktree_dirty"] is True
    assert "scratch.txt" not in manifest_text(manifest)
    assert manifest["entry_point"] == "academy_repro.experiment.execute"
