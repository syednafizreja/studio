"""Run a CalculiX deck when ccx is on PATH. A missing executable is not a result."""

import os
import re
import shutil
import subprocess
from pathlib import Path


def find_ccx():
    """Return a CalculiX executable.

    Ubuntu names it ccx. CCX may point at one file, including a path
    that contains spaces. The Windows bundle from www.dhondt.de that was
    run here is ccx_i4_static.exe. ccx_i8.exe from that zip did not start.
    """
    named = os.environ.get("CCX")
    if named and Path(named).is_file():
        return named
    names = (
        "ccx",
        "ccx.exe",
        "ccx_i4_static",
        "ccx_i4_static.exe",
        "ccx_static",
        "ccx_static.exe",
        "ccx_dynamic",
        "ccx_dynamic.exe",
    )
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    return None


def run_deck(inp_path, executable=None):
    """Run ccx on one deck. The job name is the file stem. Returns the process result.

    CalculiX reads the stem and appends .inp itself. The working directory
    is the deck directory so .dat and .frd land beside it.
    """
    inp_path = Path(inp_path)
    program = executable or find_ccx()
    if program is None:
        raise FileNotFoundError("CalculiX ccx was not found on PATH.")
    def once(args):
        return subprocess.run(
            args,
            cwd=str(inp_path.parent),
            capture_output=True,
            text=True,
            check=False,
        )

    completed = once([program, inp_path.stem])
    blob = f"{completed.stdout}\n{completed.stderr}"
    if completed.returncode != 0 and "-i" in blob and "jobname" in blob.lower():
        completed = once([program, "-i", inp_path.stem])
    return completed


def displacement_table(dat_text):
    """Read nodal displacements from a .dat print block.

    The block header contains 'displacements'. The following lines start
    with a node id and three components until a blank line.
    """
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
            if rows:
                break
            continue
        parts = line.split()
        if len(parts) < 4:
            collecting = False
            if rows:
                break
            continue
        try:
            node = int(float(parts[0]))
            rows[node] = tuple(float(part) for part in parts[1:4])
        except ValueError:
            if rows:
                break
            collecting = False
    return rows


def stress_table(dat_text):
    """Read the first stress block. Each line starts with an element id."""
    rows = {}
    collecting = False
    for line in dat_text.splitlines():
        lower = line.lower()
        if "stresses" in lower and "for set" in lower:
            collecting = True
            continue
        if not collecting:
            continue
        if not line.strip():
            if rows:
                break
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        try:
            element = int(float(parts[0]))
        except ValueError:
            if rows:
                break
            continue
        rows[element] = tuple(float(part) for part in parts[1:])
    return rows


def buckle_factors(text):
    """Factors from a *BUCKLE print. They are in the .dat file, one mode per line."""
    factors = []
    collecting = False
    for line in text.splitlines():
        upper = line.upper()
        if "FACTOR" in upper and "BUCKLING" not in upper:
            collecting = True
            continue
        if "BUCKLING" in upper:
            continue
        if not collecting:
            continue
        parts = line.split()
        if len(parts) != 2:
            if factors:
                break
            continue
        try:
            int(float(parts[0]))
            factors.append(float(parts[1]))
        except ValueError:
            if factors:
                break
            continue
    return factors


def frd_displacements(text):
    """Nodal displacements from the last DISP block of an ASCII .frd file.

    Each component is 12 characters wide. A minus sign consumes the separator,
    so the numbers can touch. The amplitude in a buckling block is the solver
    normalisation, not a physical displacement in metres.
    """
    rows = {}
    capturing = False
    for line in text.splitlines():
        if line.startswith(" -4") and "DISP" in line:
            rows = {}
            capturing = True
            continue
        if capturing and line.startswith(" -3"):
            capturing = False
            continue
        if not capturing or not line.startswith(" -1"):
            continue
        match = re.match(r"^\s*-1\s+(\d+)(.*)$", line)
        if not match or len(match.group(2)) < 36:
            continue
        blob = match.group(2)
        rows[int(match.group(1))] = tuple(float(blob[start:start + 12]) for start in range(0, 36, 12))
    return rows


def noteworthy_lines(log):
    """CalculiX *ERROR and *WARNING lines. The GPL banner is not a warning."""
    found = []
    for line in log.splitlines():
        upper = line.upper()
        if "*ERROR" in upper or "*WARNING" in upper:
            found.append(line.strip())
    return found
