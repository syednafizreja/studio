# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Teaching figures of the chain and of one quadrature comparison.

The page does not show these files. Run this script on your computer.
A smooth line is not a validation.
"""

import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import linalg as la


def main():
    samples = Path(__file__).resolve().parents[1] / "samples"
    samples.mkdir(exist_ok=True)
    figure, axes = plt.subplots(figsize=(6.4, 3.2))
    for members, colour in ((2, "#22d3ee"), (3, "#9aa3ab")):
        _full, _reduced, _load, displacements = la.classroom_chain(members)
        axes.plot(range(members + 1), displacements, marker="o", color=colour, label=f"{members} springs")
    axes.set_xlabel("Node")
    axes.set_ylabel("Displacement (m)")
    axes.set_title("Teaching spring chain, left node fixed, 10 N at the tip")
    axes.legend()
    figure.tight_layout()
    chain_path = samples / "chain_displacement.png"
    figure.savefig(chain_path, dpi=120)
    plt.close(figure)

    panels = [2, 4, 8, 16]
    errors = [abs(la.trapezoid(lambda t: t ** 4, 0.0, 1.0, count) - 0.2) for count in panels]
    figure, axes = plt.subplots(figsize=(6.4, 3.2))
    axes.plot(panels, errors, marker="o", color="#22d3ee")
    axes.set_xlabel("Trapezoidal panels")
    axes.set_ylabel("Absolute error for t^4 on [0, 1]")
    axes.set_title("Approximation error, not a spring stiffness")
    figure.tight_layout()
    quad_path = samples / "quadrature_t4.png"
    figure.savefig(quad_path, dpi=120)
    plt.close(figure)
    print(chain_path.name)
    print(quad_path.name)


if __name__ == "__main__":
    main()
