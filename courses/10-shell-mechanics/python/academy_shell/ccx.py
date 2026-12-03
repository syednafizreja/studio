"""Run CalculiX when an executable is present. A missing program is not a result."""

import os
import shutil
import subprocess
from pathlib import Path


def find_ccx():
    """Return a CalculiX executable, or None.

    Ubuntu names it ccx. A conda build may be ccx.exe beside its DLLs.
    CCX may point at one file. The runner puts that file's directory on PATH
    so the DLLs load. This is not a substitute for a finished analysis.
    """
    named = os.environ.get("CCX")
    if named and Path(named).is_file():
        return named
    for name in ("ccx", "ccx.exe", "ccx_static", "ccx_static.exe"):
        found = shutil.which(name)
        if found:
            return found
    return None


def run_deck(inp_path, executable=None):
    """Run ccx on one deck. The job name is the file stem."""
    inp_path = Path(inp_path)
    program = executable or find_ccx()
    if program is None:
        raise FileNotFoundError("CalculiX ccx was not found on PATH.")
    env = os.environ.copy()
    program_path = Path(program).resolve()
    extra = [str(program_path.parent)]
    mingw = program_path.parent.parent / "mingw-w64" / "bin"
    if mingw.is_dir():
        extra.append(str(mingw))
    env["PATH"] = os.pathsep.join(extra) + os.pathsep + env.get("PATH", "")
    return subprocess.run(
        [program, inp_path.stem],
        cwd=inp_path.parent,
        capture_output=True,
        text=True,
        check=False,
        env=env,
    )


def displacement_table(dat_text):
    """Read every nodal displacement block. Later blocks replace earlier nodes."""
    rows = {}
    collecting = False
    for line in dat_text.splitlines():
        lower = line.lower()
        if "displacements" in lower and "for set" in lower:
            collecting = True
            continue
        if not collecting:
            continue
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) < 4:
            collecting = False
            continue
        try:
            node = int(float(parts[0]))
            rows[node] = tuple(float(part) for part in parts[1:4])
        except ValueError:
            collecting = False
    return rows


def reaction_table(dat_text):
    """Read nodal reaction forces from a .dat print of RF."""
    rows = {}
    collecting = False
    for line in dat_text.splitlines():
        lower = line.lower()
        if "forces" in lower and "for set" in lower and "total force" not in lower:
            collecting = True
            continue
        if not collecting:
            continue
        if not line.strip():
            continue
        parts = line.split()
        if len(parts) < 4:
            collecting = False
            continue
        try:
            node = int(float(parts[0]))
            rows[node] = tuple(float(part) for part in parts[1:4])
        except ValueError:
            collecting = False
    return rows


def read_dat(path):
    return Path(path).read_text(encoding="latin1", errors="replace")
