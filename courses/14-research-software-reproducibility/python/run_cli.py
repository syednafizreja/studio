"""Isolated entry point. Inserts this directory and runs the command line."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from academy_repro.cli import main  # noqa: E402

raise SystemExit(main())
