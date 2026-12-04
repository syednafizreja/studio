"""Hashes and a provenance manifest.

SHA-256 identifies bytes under FIPS 180-4. A matching hash does not prove
that the beam model is correct, that the load was measured, or that another
machine will repeat every floating-point operation.

The manifest is built from an explicit dictionary. It does not read
environment variables, home directories, tokens, or command history.
A timestamp is stored under "run" because two equal scientific outputs can
still be written at different times. That field is not part of the
experiment identifier.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
from datetime import datetime, timezone
from pathlib import Path

from academy_repro import __version__
from academy_repro.config import BeamConfig, canonical_json


def sha256_bytes(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def sha256_text(text: str) -> str:
    return sha256_bytes(text.encode("utf-8"))


def file_sha256(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def experiment_id(config: BeamConfig) -> str:
    return sha256_text(canonical_json(config))


def _git(root: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(root), *args],
        check=True,
        capture_output=True,
        text=True,
        timeout=30,
    )


def source_state(root: Path) -> dict:
    """Return the repository HEAD and whether the worktree is dirty.

    File names from `git status` are not stored. A SHA names a commit. It
    does not, by itself, prove that the working tree matches that commit.
    A failed status check keeps a valid SHA and records the dirty flag as
    unknown. The caller that writes outputs reads this before those writes.
    """
    try:
        head = _git(root, "rev-parse", "HEAD")
    except (OSError, subprocess.SubprocessError):
        return {"source_revision": "unavailable", "worktree_dirty": None}
    sha = head.stdout.strip()
    if len(sha) != 40 or any(char not in "0123456789abcdef" for char in sha):
        return {"source_revision": "unavailable", "worktree_dirty": None}
    try:
        status = _git(root, "status", "--porcelain")
    except (OSError, subprocess.SubprocessError):
        return {"source_revision": sha, "worktree_dirty": None}
    return {
        "source_revision": sha,
        "worktree_dirty": bool(status.stdout.strip()),
    }


def build_manifest(
    config: BeamConfig,
    input_name: str,
    input_digest: str,
    output_digests: dict[str, str],
    repo_root: Path,
    entry_point: str,
    started_utc: str | None = None,
    source: dict | None = None,
) -> dict:
    state = source if source is not None else source_state(repo_root)
    clock = started_utc or datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")
    return {
        "kind": "academy_repro.manifest.v1",
        "experiment_id": experiment_id(config),
        "configuration_sha256": sha256_text(canonical_json(config)),
        "input_sha256": {input_name: input_digest},
        "source_revision": state["source_revision"],
        "worktree_dirty": state["worktree_dirty"],
        "python_version": _python_version(),
        "dependencies": {
            "academy_repro": __version__,
            "third_party_on_execution_path": "none",
        },
        "entry_point": entry_point,
        "random_seed": config.seed,
        "sample_count": config.sample_count,
        "generator": "lcg-1664525-box-muller",
        "output_sha256": dict(sorted(output_digests.items())),
        "limits": {
            "hash_proves": "byte identity of the named files under SHA-256",
            "hash_does_not_prove": "model correctness, physical validity, or identical results on every processor",
            "timestamp_is_not_part_of_experiment_id": True,
        },
        "run": {"started_utc": clock},
    }


def manifest_text(manifest: dict) -> str:
    return json.dumps(manifest, sort_keys=True, indent=2) + "\n"


def _python_version() -> str:
    import sys

    return sys.version.split()[0]
