# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
"""Write the teaching diagrams as SVG. Standard library only."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "python"))
import statics as st

OUT = Path(__file__).resolve().parents[1] / "samples" / "beam.svg"


def polyline(points):
    return " ".join(f"{x:.2f},{y:.2f}" for x, y in points)


def main():
    shear = []
    moment = []
    curve = []
    for i in range(61):
        x = 6.0 * i / 60.0
        side = "left" if x <= 2.0 else "right"
        shear.append((40 + x * 90, 80 - st.shear_point_n(x, side) / 1000.0 * 4))
        moment.append((40 + x * 90, 180 - st.moment_point_n_m(x) / 1000.0 * 3))
        curve.append((40 + x * 90, 250 + st.deflection_down_m(x) * 1000.0 * 8))
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 320" role="img">
  <title>Classroom beam. Shear, sagging moment, and downward displacement.</title>
  <desc>The 12 kN load is 2 m from the left on a 6 m span. Shear is 8 kN then -4 kN. The peak moment is 16 kN m. The displacement under the load is 6.4 mm downward. This is a teaching figure, not a project result.</desc>
  <rect width="640" height="320" fill="#09090a"/>
  <polyline points="{polyline(shear)}" fill="none" stroke="#22d3ee" stroke-width="2"/>
  <polyline points="{polyline(moment)}" fill="none" stroke="#c6b59a" stroke-width="2"/>
  <polyline points="{polyline(curve)}" fill="none" stroke="#ecebe8" stroke-width="2"/>
  <text x="40" y="28" fill="#9aa3ab" font-size="13" font-family="sans-serif">Cyan shear. Sand moment. Ink displacement, downward positive, magnified.</text>
</svg>
'''
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(svg, encoding="utf-8", newline="\n")
    print("wrote", OUT.name)
    if abs(st.deflection_down_m(2.0) * 1000.0 - 6.4) > 1e-9:
        raise SystemExit("The figure would show the wrong displacement.")


if __name__ == "__main__":
    main()
