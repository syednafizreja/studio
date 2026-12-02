# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Run the project script. The project file is the solution."""

import runpy
from pathlib import Path

runpy.run_path(str(Path(__file__).resolve().parents[1] / "project" / "spring_chain_study.py"), run_name="__main__")
