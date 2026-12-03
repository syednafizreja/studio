"""Educational CalculiX decks. They do not import ShellForm or ShellBench."""

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CALCULIX = ROOT / "calculix"

# Beam-equivalent strip. nu = 0 so D = E t^3 / 12. Total tip load 10 N.
CANTILEVER = {
    "length_m": 2.0,
    "width_m": 0.2,
    "thickness_m": 0.02,
    "e_pa": 200.0e9,
    "nu": 0.0,
    "load_n": 10.0,
    "elements": 4,
}

# MacNeal and Harder geometry as recorded in ShellBench validation/benchmarks.csv
# at commit e3a724f. Supports follow that file's whole-roof translational set.
# The mesh and the run belong to this course.
SCORDELIS = {
    "radius": 25.0,
    "length": 50.0,
    "half_angle_deg": 40.0,
    "thickness": 0.25,
    "e": 4.32e8,
    "nu": 0.0,
    "area_load": 90.0,
    "target": 0.3024,
}


def _s8_strip(length_m, width_m, n_el):
    nx = n_el * 2

    def nid(i, j):
        return j * (nx + 1) + i + 1

    nodes = []
    for j in range(3):
        for i in range(nx + 1):
            nodes.append((nid(i, j), length_m * i / nx, width_m * j / 2.0, 0.0))
    elements = []
    for e, i in enumerate(range(0, nx, 2), start=1):
        elements.append((e, [
            nid(i, 0), nid(i + 2, 0), nid(i + 2, 2), nid(i, 2),
            nid(i + 1, 0), nid(i + 2, 1), nid(i + 1, 2), nid(i, 1),
        ]))
    root = [nid(0, 0), nid(0, 1), nid(0, 2)]
    tip = nid(nx, 1)
    return nodes, elements, root, tip


def cantilever_text(spec=None, nlgeom=False):
    """S8R strip, root fixed through rotations, tip load in -z on the midside node."""
    spec = CANTILEVER if spec is None else spec
    nodes, elements, root, tip = _s8_strip(spec["length_m"], spec["width_m"], spec["elements"])
    lines = [
        "** Educational cantilever strip. Not ShellForm. nu = 0 so the beam formula uses E I.",
        "*NODE",
    ]
    lines += [f"{n}, {x:.8f}, {y:.8f}, {z:.8f}" for n, x, y, z in nodes]
    lines.append("*ELEMENT, TYPE=S8R, ELSET=PLATE")
    lines += [str(e) + ", " + ", ".join(str(n) for n in conn) for e, conn in elements]
    lines += ["*NSET, NSET=ROOT", ", ".join(str(n) for n in root), "*NSET, NSET=TIP", str(tip)]
    lines += [
        "*MATERIAL, NAME=STEEL",
        "*ELASTIC",
        f"{spec['e_pa']}, {spec['nu']}",
        "*SHELL SECTION, ELSET=PLATE, MATERIAL=STEEL",
        f"{spec['thickness_m']}",
        "*BOUNDARY",
        "ROOT, 1, 6, 0.0",
        "*STEP",
        "*STATIC, NLGEOM" if nlgeom else "*STATIC",
        "*CLOAD",
        f"TIP, 3, {-spec['load_n']}",
        "*NODE PRINT, NSET=TIP",
        "U",
        "*NODE PRINT, NSET=ROOT",
        "RF",
        "*END STEP",
    ]
    return "\n".join(lines) + "\n", tip


def scordelis_text(n_quarter):
    """Whole Scordelis-Lo roof, 2n by 2n S8R elements. Translations only.

    Returns the deck and the free-edge midpoint node. Vertical displacement is -uz.
    Density is area_load / thickness because gravity acceleration is 1.
    """
    p = SCORDELIS
    radius = p["radius"]
    half = math.radians(p["half_angle_deg"])
    nu = nv = 2 * n_quarter

    def surface(u, v):
        angle = (2.0 * v - 1.0) * half
        return (
            radius * math.sin(angle),
            (u - 0.5) * p["length"],
            radius * math.cos(angle),
        )

    grid = {}
    nodes = {}
    for j in range(2 * nv + 1):
        for i in range(2 * nu + 1):
            if i % 2 and j % 2:
                continue
            grid[(i, j)] = len(grid) + 1
            nodes[grid[(i, j)]] = surface(i / (2 * nu), j / (2 * nv))
    elements = []
    for jj in range(nv):
        for ii in range(nu):
            i, j = 2 * ii, 2 * jj
            elements.append(tuple(grid[c] for c in (
                (i, j), (i + 2, j), (i + 2, j + 2), (i, j + 2),
                (i + 1, j), (i + 2, j + 1), (i + 1, j + 2), (i, j + 1),
            )))
    watch = grid[(2 * n_quarter, 4 * n_quarter)]
    density = p["area_load"] / p["thickness"]
    lines = [
        "** Educational Scordelis-Lo roof. Whole shell, translational supports.",
        "** Not a ShellForm model and not a ShellBench output file.",
        "*NODE",
    ]
    lines += [f"{num},{x:.10g},{y:.10g},{z:.10g}" for num, (x, y, z) in nodes.items()]
    lines.append("*ELEMENT, TYPE=S8R, ELSET=SHELL")
    lines += [str(k) + "," + ",".join(str(v) for v in el) for k, el in enumerate(elements, start=1)]
    numbers = list(nodes)
    lines.append("*NSET, NSET=OUT")
    for start in range(0, len(numbers), 12):
        lines.append(",".join(str(v) for v in numbers[start:start + 12]))
    lines += [
        "*MATERIAL, NAME=MAT",
        "*ELASTIC",
        f"{p['e']}, {p['nu']}",
        "*DENSITY",
        f"{density}",
        "*SHELL SECTION, ELSET=SHELL, MATERIAL=MAT",
        f"{p['thickness']}",
        "*BOUNDARY",
        f"{grid[(2 * n_quarter, 2 * n_quarter)]}, 2, 2, 0",
    ]
    for (i, _), node in grid.items():
        if i in (0, 4 * n_quarter):
            lines.append(f"{node}, 1, 1, 0")
            lines.append(f"{node}, 3, 3, 0")
    lines += [
        "*STEP",
        "*STATIC",
        "*DLOAD",
        "SHELL, GRAV, 1.0, 0, 0, -1",
        "*NODE PRINT, NSET=OUT",
        "U",
        "*END STEP",
    ]
    return "\n".join(lines) + "\n", watch


def write_decks(folder=CALCULIX):
    """Write the decks this course runs. Returns {name: watch node}."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    text, tip = cantilever_text()
    (folder / "cantilever_s8r.inp").write_text(text, encoding="utf-8")
    text, _tip = cantilever_text(nlgeom=True)
    (folder / "cantilever_nlgeom.inp").write_text(text, encoding="utf-8")
    watches = {"cantilever_s8r": tip, "cantilever_nlgeom": tip}
    for n in (2, 4):
        text, watch = scordelis_text(n)
        (folder / f"scordelis_n{n}.inp").write_text(text, encoding="utf-8")
        watches[f"scordelis_n{n}"] = watch
    return watches


def beam_tip(spec=None):
    """Euler-Bernoulli tip deflection, negative when the load is downward."""
    spec = CANTILEVER if spec is None else spec
    inertia = spec["width_m"] * spec["thickness_m"] ** 3 / 12.0
    delta = spec["load_n"] * spec["length_m"] ** 3 / (3.0 * spec["e_pa"] * inertia)
    return -delta
