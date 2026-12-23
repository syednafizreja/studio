"""C++ transcription of niti_update. The executable is built, not skipped."""

import os
import subprocess
from pathlib import Path

import pytest

from academy_materials.parameters import NiTiParams
from academy_materials.superelastic import niti_update

ROOT = Path(__file__).resolve().parents[1]
EXE = Path(os.environ.get("NITI_CONFORMANCE", ROOT / "native" / "build" / "niti_conformance.exe"))
if not EXE.is_file():
    alt = ROOT / "native" / "build" / "niti_conformance"
    EXE = alt if alt.is_file() else EXE


def _exe() -> Path:
    if not EXE.is_file():
        raise AssertionError(f"NiTi conformance executable is missing: {EXE}")
    return EXE


def _paths() -> dict[str, list[float]]:
    return {
        "elastic": [0.001, 0.002, 0.0],
        "forward": [0.002 * index for index in range(1, 16)],
        "partial": [0.02, 0.015, 0.012, 0.008],
        "cycle": [0.02, 0.0, -0.02, 0.0, 0.02, 0.0],
        "saturation": [0.08, 0.09, 0.07],
        "signed": [-0.02, -0.03, -0.01, 0.0],
    }


def test_cpp_update_matches_python_on_each_path():
    params = NiTiParams()
    exe = _exe()
    for name, strains in _paths().items():
        zed = 0.0
        expected = []
        for strain in strains:
            stress, zed, tangent = niti_update(strain, zed, params)
            expected.append((stress, zed, tangent))
        payload = " ".join(
            str(value)
            for value in (
                params.E,
                params.eps_L,
                params.sigma_Ms,
                params.sigma_Mf,
                params.sigma_As,
                params.sigma_Af,
                params.H_f,
                params.H_r,
                0.0,
                len(strains),
                *strains,
            )
        )
        completed = subprocess.run([str(exe), "update"], input=payload, text=True, capture_output=True)
        assert completed.returncode == 0, completed.stderr
        lines = completed.stdout.strip().splitlines()
        assert len(lines) == len(expected), name
        for index, (stress, fraction, tangent) in enumerate(expected):
            got = [float(value) for value in lines[index].split()]
            assert got[0] == pytest.approx(stress, abs=1e-9)
            assert got[1] == pytest.approx(fraction, abs=1e-12)
            assert got[2] == pytest.approx(tangent, abs=1e-9)


def test_cpp_state_transactions_do_not_accumulate_or_share():
    completed = subprocess.run([str(_exe()), "state"], text=True, capture_output=True)
    assert completed.returncode == 0, completed.stderr
    assert "state_ok 1" in completed.stdout
