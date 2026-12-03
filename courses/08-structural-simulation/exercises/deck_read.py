"""Read the bar deck. This file does not solve it."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "python"))

from academy_sim.deck import parse_deck


def main():
    text = (ROOT / "calculix" / "bar_truss.inp").read_text(encoding="utf-8")
    parsed = parse_deck(text)
    print("element", parsed["elements"][0]["type"])
    print("nodes", len(parsed["nodes"]))
    print("keywords", len(parsed["keywords"]))


if __name__ == "__main__":
    main()
