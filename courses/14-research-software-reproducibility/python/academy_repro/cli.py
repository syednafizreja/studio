"""Command line for the classroom beam experiment."""

from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from academy_repro.config import ConfigError
from academy_repro.experiment import execute

LOG = logging.getLogger("academy_repro")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="academy-repro",
        description="Run the Course 14 simply supported beam experiment.",
    )
    parser.add_argument("--config", required=True, help="Path to a beam JSON file.")
    parser.add_argument("--outdir", required=True, help="Directory for results, samples, the report, and the manifest.")
    parser.add_argument(
        "--repo-root",
        default="",
        help="Repository root used only to read the Git revision. Defaults to the current directory.",
    )
    return parser


def command_text(config: Path, outdir: Path, cwd: Path) -> str:
    """Command recorded in the manifest. Paths outside the work directory keep only the file name."""

    def shown(path: Path) -> str:
        try:
            return path.resolve().relative_to(cwd.resolve()).as_posix()
        except ValueError:
            return path.name

    return f"python -I python/run_cli.py --config {shown(config)} --outdir {shown(outdir)}"


def main(argv: list[str] | None = None) -> int:
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as error:
        code = error.code
        return int(code) if isinstance(code, int) else 2
    cwd = Path.cwd()
    config = Path(args.config)
    outdir = Path(args.outdir)
    repo = Path(args.repo_root).resolve() if args.repo_root else cwd
    try:
        execute(config, outdir, repo, command_text(config, outdir, cwd))
    except ConfigError as error:
        LOG.error("%s", error)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
