"""CalculiX discovery. A path with spaces must stay one argument."""

import os
import shlex
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))

from solvers.calculix_run import find_ccx, frd_displacements, run_deck


def test_find_ccx_uses_an_explicit_path_with_spaces(tmp_path, monkeypatch):
    folder = tmp_path / "ccx tools"
    folder.mkdir()
    program = folder / "ccx_i4_static.exe"
    program.write_bytes(b"")
    monkeypatch.setenv("CCX", str(program))
    assert find_ccx() == str(program)


def test_find_ccx_recognises_the_static_windows_name(tmp_path, monkeypatch):
    monkeypatch.delenv("CCX", raising=False)
    folder = tmp_path / "bin"
    folder.mkdir()
    program = folder / "ccx_i4_static.exe"
    program.write_text("#!/bin/sh\nexit 0\n", encoding="utf-8")
    program.chmod(0o755)
    monkeypatch.setenv("PATH", str(folder))
    found = find_ccx()
    assert found is not None
    assert Path(found).name.lower() == "ccx_i4_static.exe"


def test_run_deck_keeps_a_spaced_path_as_one_argument(tmp_path, monkeypatch):
    folder = tmp_path / "ccx tools"
    folder.mkdir()
    capture = folder / "args.txt"
    if os.name == "nt":
        program = folder / "ccx_i4_static.cmd"
        program.write_text(
            "\r\n".join([
                "@echo off",
                f'echo %~1> "{capture}"',
                "exit /b 0",
                "",
            ]),
            encoding="utf-8",
        )
    else:
        program = folder / "ccx_i4_static.exe"
        program.write_text(
            "#!/bin/sh\n" + f"printf '%s\\n' \"$1\" > {shlex.quote(str(capture))}\n",
            encoding="utf-8",
        )
        program.chmod(0o755)
    inp = folder / "job name.inp"
    inp.write_text("*NODE\n1, 0, 0, 0\n", encoding="utf-8")
    monkeypatch.setenv("CCX", str(program))
    completed = run_deck(inp)
    assert completed.returncode == 0, completed.stderr
    assert capture.read_text(encoding="utf-8").strip() == "job name"


def test_frd_displacement_components_may_touch():
    line = " -1       226-1.45418E-21 2.91910E-21-6.55588E-09"
    rows = frd_displacements(" -4  DISP        4    1\n" + line + "\n -3\n")
    ux, uy, uz = rows[226]
    assert ux == pytest.approx(-1.45418e-21)
    assert uy == pytest.approx(2.91910e-21)
    assert uz == pytest.approx(-6.55588e-9)
