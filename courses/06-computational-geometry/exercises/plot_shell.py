# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Save a section of the educational shell. The curve is the equation, sampled for the pen."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import geometry as g

def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    import numpy as np
    xs = np.linspace(-4.0, 4.0, 81)
    ys = [g.shell_height(float(x), 0.0) for x in xs]
    figure, axis = plt.subplots(figsize=(6, 3))
    axis.plot(xs, ys, color="#22d3ee")
    axis.set_xlabel("x (m)")
    axis.set_ylabel("y (m), up")
    axis.set_title("Educational shell section at z = 0")
    figure.tight_layout()
    out = Path(__file__).resolve().parents[1] / "samples" / "shell.svg"
    figure.savefig(out)
    print("wrote", out.name)

if __name__ == "__main__":
    main()
