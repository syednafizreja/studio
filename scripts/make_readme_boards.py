# scripts/make_readme_boards.py
"""Draw the three README boards from the lesson and the homepage.

GitHub shows each file through an img tag, so motion is CSS and SMIL
inside the SVG. The static drawing is the figure. Animation only brings
the active part forward, and it stops under prefers-reduced-motion.

The count marks are read from src/rooms.js and rounded the way the room
sentences round them. The open path is read from the homepage. Nothing
here edits the lesson or the homepage.

Run: python scripts/make_readme_boards.py
"""

from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROOMS = ROOT / "src" / "rooms.js"
HOME = ROOT / "index.html"
COURSE = ROOT / "courses" / "01-engineering-foundations" / "index.html"
ASSETS = ROOT / "assets"

PAPER = "#07090f"
PANEL = "#0c121b"
LINE = "#243246"
INK = "#f4f1ea"
MUTED = "#93a0b0"
DIM = "#66778a"
STEEL = "#7f93a3"
MEMBER = "#c5d0d8"
HOT = "#9fd8dc"
HOT_SOFT = "#d8f7f6"
SAND = "#d2c0a0"
SANS = '"Segoe UI", Helvetica, Arial, sans-serif'
SERIF = 'Georgia, Palatino, "Times New Roman", serif'
MONO = '"Segoe UI Mono", ui-monospace, Consolas, monospace'

CHAPTERS = ("arrows", "members", "shape", "thickness", "count")
COURSE_TITLE = "Engineering Mathematics and Computational Foundations"

HYPE = (
    "passionate",
    "cutting-edge",
    "groundbreaking",
    "delve",
    "optimized",
    "showcase",
)

BOXES: list[tuple[float, float, float, float, str]] = []
BLOCKS: list[tuple[float, float, float, float, str]] = []


def reset_layout() -> None:
    BOXES.clear()
    BLOCKS.clear()


def width_of(text: str, size: float, kind: str) -> float:
    factor = {"mono": 0.62, "serif": 0.52, "sans": 0.50}[kind]
    return len(text) * size * factor


def text(
    x: float,
    y: float,
    body: str,
    cls: str,
    size: float,
    kind: str,
    anchor: str = "start",
    fill: str | None = None,
) -> str:
    wide = width_of(body, size, kind)
    if anchor == "middle":
        x0 = x - wide / 2
    elif anchor == "end":
        x0 = x - wide
    else:
        x0 = x
    BOXES.append((x0, y - size, x0 + wide, y + 3, body))
    extra = f' fill="{fill}"' if fill else ""
    anchor_attr = f' text-anchor="{anchor}"' if anchor != "start" else ""
    return f'<text class="{cls}" x="{x:.1f}" y="{y:.1f}"{anchor_attr}{extra}>{body}</text>'


def block(x0: float, y0: float, x1: float, y1: float, name: str) -> None:
    BLOCKS.append((x0, y0, x1, y1, name))


def overlaps() -> list[str]:
    found = []
    for i, item in enumerate(BOXES):
        for other in BOXES[i + 1 :]:
            if item[0] < other[2] - 1 and other[0] < item[2] - 1 and item[1] < other[3] - 1 and other[1] < item[3] - 1:
                found.append(f"text '{item[4]}' meets '{other[4]}'")
        for wall in BLOCKS:
            if item[0] < wall[2] - 1 and wall[0] < item[2] - 1 and item[1] < wall[3] - 1 and wall[1] < item[3] - 1:
                found.append(f"text '{item[4]}' meets {wall[4]}")
    return found


def assert_clear(name: str) -> None:
    hits = overlaps()
    reset_layout()
    if hits:
        raise SystemExit(name + "\n" + "\n".join(hits[:20]))


def rounded_percent(fraction: float, digits: int) -> str:
    """Match Math.round on a positive fraction, then the lesson's toFixed."""
    factor = 10 ** digits
    value = abs(fraction) * 100 * factor
    rounded = math.floor(value + 0.5)
    return f"{rounded / factor:.{digits}f}"


def _rooms(text: str) -> list[tuple[str, str, str]]:
    found = re.findall(
        r'\n  \{\n    id: "([^"]+)",\n    chapter: "([^"]+)",(.*?)\n  \},',
        text,
        re.S,
    )
    if len(found) != 40:
        raise SystemExit(f"expected 40 rooms, found {len(found)}")
    return found


def _field(body: str, name: str) -> str:
    match = re.search(rf'{name}: "((?:\\.|[^"\\])*)"', body)
    if not match:
        raise SystemExit(f"missing {name}")
    return match.group(1)


def _mark(body: str) -> float:
    match = re.search(r"\n      mark: ([0-9.]+)", body)
    if not match:
        raise SystemExit("missing mark")
    return float(match.group(1))


def load() -> dict[str, str]:
    source = ROOMS.read_text(encoding="utf-8")
    chapters = re.search(r"export const chapters = \[(.*?)\];", source, re.S)
    if not chapters:
        raise SystemExit("chapters array missing")
    ids = re.findall(r'id: "([^"]+)"', chapters.group(1))
    if tuple(ids) != CHAPTERS:
        raise SystemExit(f"chapter order changed: {ids}")
    rooms = _rooms(source)
    per = {name: 0 for name in CHAPTERS}
    for _room_id, chapter, _body in rooms:
        if chapter not in per:
            raise SystemExit(f"unknown chapter {_room_id}")
        per[chapter] += 1
    if any(count != 8 for count in per.values()):
        raise SystemExit(f"rooms per chapter drifted: {per}")
    ks = re.findall(r"(?<![A-Za-z])k: (\d+)", source)
    if not ks or set(ks) != {"16"}:
        raise SystemExit(f"a section constant changed: {ks}")

    by_id = {room_id: body for room_id, _chapter, body in rooms}
    cut = _mark(by_id["cut"])
    whole = _mark(by_id["whole"])
    floor = rounded_percent(cut, 1)
    building = rounded_percent(whole, 2)
    quoted = rounded_percent(whole, 1)
    if floor not in _field(by_id["cut"], "done"):
        raise SystemExit("the floor sentence no longer states the rounded mark")
    whole_done = _field(by_id["whole"], "done")
    if building not in whole_done or floor not in whole_done:
        raise SystemExit("the building sentence no longer states both cuts")
    held = _field(by_id["held"], "done")
    if "32 of 33" not in held or quoted not in held:
        raise SystemExit("the quoted sentence no longer states 32 of 33 and the one-decimal median")
    caveat = _field(by_id["held"], "caveat")
    if "not a life-cycle total" not in caveat:
        raise SystemExit("the limit sentence changed")
    if _mark(by_id["rose"]) != 32:
        raise SystemExit("the lighter-building mark is no longer 32")
    if "32 came in lighter" not in _field(by_id["rose"], "done"):
        raise SystemExit("the lighter-building sentence changed")

    home = HOME.read_text(encoding="utf-8")
    paths = re.search(r'id="paths".*?</section>', home, re.S)
    if not paths:
        raise SystemExit("paths section missing")
    block_html = paths.group(0)
    for sentence in (
        "Pathways 01 and 02 are available to begin.",
        "All twelve pathways are available.",
        "No path is planned.",
    ):
        if sentence not in block_html:
            raise SystemExit(f"the pathway sentence changed: {sentence}")
    if "partly open" in block_html or 'data-state="partial"' in block_html or 'data-state="planned"' in block_html:
        raise SystemExit("a closed pathway badge returned to the paths section")
    if "Sixteen taught courses" not in home:
        raise SystemExit("the course count on the homepage changed")
    pathway_page = (ROOT / "pathways.html").read_text(encoding="utf-8")
    if "No pathway is in development" not in pathway_page:
        raise SystemExit("the development sentence changed")
    if "All twelve pathways are available." not in pathway_page:
        raise SystemExit("the pathway page no longer says all twelve are available")

    course = COURSE.read_text(encoding="utf-8")
    if f"<h1>{COURSE_TITLE}</h1>" not in course:
        raise SystemExit("course 01 title changed")
    if 'data-state="now"' not in course:
        raise SystemExit("course 01 is no longer marked open")

    return {
        "floor": floor,
        "building": building,
        "quoted": quoted,
    }


def style() -> str:
    return f'''
    .eye {{ fill: {DIM}; font-family: {MONO}; font-size: 12px; letter-spacing: 2.4px; }}
    .name {{ fill: {INK}; font-family: {SERIF}; font-size: 28px; }}
    .sentence {{ fill: {MUTED}; font-family: {SANS}; font-size: 15px; }}
    .result {{ fill: {INK}; font-family: {SERIF}; font-size: 18px; }}
    .stat {{ fill: {INK}; font-family: {SERIF}; font-size: 28px; }}
    .title {{ fill: {INK}; font-family: {SERIF}; font-size: 22px; }}
    .note {{ fill: {MUTED}; font-family: {MONO}; font-size: 12px; }}
    .sandnote {{ fill: {SAND}; font-family: {SERIF}; font-size: 16px; }}
    .label {{ fill: {DIM}; font-family: {MONO}; font-size: 11px; letter-spacing: 1.1px; }}
    .index {{ fill: {DIM}; font-family: {MONO}; font-size: 12px; letter-spacing: 1.6px; }}
    .tick {{ fill: none; stroke: {LINE}; stroke-width: 1; }}
    .steel {{ fill: none; stroke: {STEEL}; stroke-width: 1.2; stroke-linejoin: round; stroke-linecap: round; }}
    .member {{ fill: none; stroke: {MEMBER}; stroke-width: 2.2; stroke-linejoin: round; stroke-linecap: square; }}
    .hot {{ fill: none; stroke: {HOT}; stroke-width: 1.7; stroke-linecap: round; }}
    .glint {{ fill: none; stroke: {HOT_SOFT}; stroke-width: 1.7; stroke-linecap: round; stroke-dasharray: 16 150; animation: glide 5.4s linear infinite; }}
    .ridge {{ fill: none; stroke: {HOT}; stroke-width: 1.7; stroke-linecap: round; stroke-dasharray: 18 210; animation: glide 4.8s linear infinite; }}
    .bead {{ fill: {HOT_SOFT}; }}
    .halo {{ fill: {HOT}; opacity: 0.28; }}
    .live {{ fill: {HOT}; animation: blink 2.8s ease-in-out infinite; }}
    .scan {{ fill: {HOT_SOFT}; opacity: 0.20; }}
    .sandline {{ fill: none; stroke: {SAND}; stroke-width: 1.4; stroke-linecap: round; }}
    .sandmove {{ fill: none; stroke: {SAND}; stroke-width: 1.6; stroke-linecap: round; stroke-dasharray: 10 90; animation: glide 7s linear infinite; }}
    @keyframes glide {{ to {{ stroke-dashoffset: -166; }} }}
    @keyframes blink {{
      0%, 100% {{ opacity: 1; }}
      50% {{ opacity: 0.25; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .glint, .ridge, .live, .scan, .sandmove {{ animation: none; }}
      .mover {{ display: none; }}
    }}'''


def chrome(width: int, height: int) -> str:
    return f'''
    <g clip-path="url(#board)">
    <rect width="{width}" height="{height}" fill="{PAPER}"/>
    <rect width="{width}" height="{height}" fill="url(#grid)"/>
    <path class="tick" d="M28 28 H72 M28 28 V72 M{width - 28} 28 H{width - 72} M{width - 28} 28 V72 M28 {height - 28} H72 M28 {height - 28} V{height - 72} M{width - 28} {height - 28} H{width - 72} M{width - 28} {height - 28} V{height - 72}"/>'''


def defs(width: int, height: int) -> str:
    return f'''<defs>
    <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
      <path d="M24 0 H0 V24" fill="none" stroke="#121a26" stroke-width="1"/>
    </pattern>
    <clipPath id="board"><rect width="{width}" height="{height}" rx="22"/></clipPath>
  </defs>'''


def frame(width: int, height: int) -> str:
    return f'<rect x="0.5" y="0.5" width="{width - 1}" height="{height - 1}" rx="22" fill="none" stroke="{LINE}"/>'


def lesson_drawing() -> str:
    """Five chapter marks. Coordinates are inside the hero panel."""
    arch = "M868 248 Q910 168 952 248"
    parts = [
        '<path class="steel" d="M680 292 H1128"/>',
        '<path class="hot" d="M688 292 L724 214"/>',
        '<polygon points="724,214 708,220 716,200" fill="#9fd8dc"/>',
        '<circle cx="736" cy="292" r="11" class="hot"/>',
        '<circle cx="736" cy="292" r="2.2" fill="#f4f1ea"/>',
        '<rect x="778" y="214" width="7" height="7" fill="#c5d0d8"/>',
        '<rect x="848" y="214" width="7" height="7" fill="#c5d0d8"/>',
        '<path class="member" d="M782 220 Q816 286 852 220"/>',
        f'<path id="arch" class="member" d="{arch}"/>',
        f'<path class="ridge" d="{arch}"/>',
        '<rect x="868" y="284" width="7" height="8" fill="#c5d0d8"/>',
        '<rect x="945" y="284" width="7" height="8" fill="#c5d0d8"/>',
        '<circle class="halo mover" r="7"><animateMotion dur="8s" repeatCount="indefinite"><mpath href="#arch"/></animateMotion></circle>',
        '<circle class="bead mover" r="3.1"><animateMotion dur="8s" repeatCount="indefinite"><mpath href="#arch"/></animateMotion></circle>',
        '<rect x="980" y="196" width="78" height="10" class="steel"/>',
        '<rect x="1008" y="206" width="16" height="40" class="hot"/>',
        '<rect x="1076" y="188" width="18" height="104" class="steel"/>',
        '<rect x="1104" y="250" width="18" height="42" class="hot"/>',
    ]
    block(660, 150, 1148, 310, "lesson")
    return "\n      ".join(parts)


def hero(facts: dict[str, str]) -> str:
    reset_layout()
    width, height = 1200, 500
    left = "\n      ".join(
        [
            text(48, 118, "Computational", "name", 28, "serif"),
            text(48, 154, "Engineering Academy", "name", 28, "serif"),
            text(48, 206, "Forty rooms, from one force", "sentence", 15, "sans"),
            text(48, 228, "to one published count.", "sentence", 15, "sans"),
            text(48, 286, f"Whole building {facts['building']}%.", "result", 18, "serif"),
            text(48, 316, f"Floor median {facts['floor']}%.", "result", 18, "serif"),
            text(48, 346, "32 of 33 buildings lighter.", "result", 18, "serif"),
            text(48, 392, "Not a life-cycle total.", "sandnote", 16, "serif"),
            text(48, 428, f"{facts['quoted']}% is that median to one decimal.", "note", 12, "mono"),
        ]
    )
    labels = "\n      ".join(
        [
            text(706, 368, "ARROWS", "label", 11, "mono", anchor="middle"),
            text(816, 368, "MEMBERS", "label", 11, "mono", anchor="middle"),
            text(910, 368, "SHAPE", "label", 11, "mono", anchor="middle"),
            text(1016, 368, "THICKNESS", "label", 11, "mono", anchor="middle"),
            text(1104, 368, "COUNT", "label", 11, "mono", anchor="middle"),
        ]
    )
    drawing = lesson_drawing()
    assert_clear("hero")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
  <title>Forty rooms. The whole-building median is {facts["building"]} percent. The floor median is {facts["floor"]} percent, and 32 of 33 buildings are lighter.</title>
  <desc>Five chapters: arrows, members, shape, thickness, and a count. {facts["quoted"]} percent is the whole-building median to one decimal place. The count is the ShellBench base case. It is not a life-cycle total. Sixteen taught courses are open, including {COURSE_TITLE}, linear algebra, statics, computational geometry, finite elements, structural simulation, structural dynamics, shell mechanics, computational materials, engineering optimisation, sustainable engineering, research software, publication, and specialisation. Pathways 01 and 02 are available to begin. All twelve pathways are available.</desc>
  {defs(width, height)}
  <style>{style()}</style>
  {chrome(width, height)}
    <circle class="live" cx="48" cy="68" r="3.4"/>
    <text class="eye" x="62" y="72">STUDIO</text>
    {left}
    <g>
      <rect x="620" y="36" width="548" height="428" rx="16" fill="{PANEL}"/>
      <rect class="scan mover" x="620" y="52" width="548" height="1.4">
        <animate attributeName="y" values="52;448;52" dur="9s" repeatCount="indefinite"/>
      </rect>
      <text class="eye" x="644" y="68">FIVE CHAPTERS</text>
      {drawing}
      {labels}
    </g>
  </g>
  <rect x="620.5" y="36.5" width="547" height="427" rx="16" fill="none" stroke="{LINE}"/>
  {frame(width, height)}
</svg>
'''


def chapter_marks() -> str:
    parts = []
    for i in range(5):
        x = 34 + i * 46
        parts.append(f'<path d="M {x} 246 V 196" class="steel"/>')
    parts.append(
        '<circle class="bead mover" r="3" cy="196">'
        '<animate attributeName="cx" values="34;34;218;218;34" keyTimes="0;0.3;0.5;0.8;1" dur="7s" repeatCount="indefinite"/>'
        "</circle>"
    )
    block(24, 186, 240, 256, "chapters")
    return "\n      ".join(parts)


def count_bars(facts: dict[str, str]) -> str:
    floor = float(facts["floor"])
    building = float(facts["building"])
    tall = 96.0
    short = tall * building / floor
    base = 268.0
    parts = [
        f'<rect x="78" y="{base - tall:.1f}" width="22" height="{tall:.1f}" class="steel"/>',
        f'<rect x="128" y="{base - short:.1f}" width="22" height="{short:.1f}" class="hot"/>',
        '<path d="M62 268 H176" class="member"/>',
    ]
    block(60, base - tall - 4, 180, base + 8, "bars")
    return "\n      ".join(parts)


def joint() -> str:
    parts = [
        '<path d="M48 250 L120 196 L196 250" class="member"/>',
        '<circle cx="120" cy="196" r="4" class="bead"/>',
        '<circle class="halo mover" cx="120" cy="196" r="8">'
        '<animate attributeName="opacity" values="0.15;0.45;0.15" dur="3.2s" repeatCount="indefinite"/>'
        "</circle>",
    ]
    block(40, 180, 210, 260, "joint")
    return "\n      ".join(parts)


def path_dots() -> str:
    parts = []
    for i in range(12):
        x = 28 + i * 20
        fill = HOT
        parts.append(f'<circle cx="{x}" cy="224" r="4" fill="{fill}"/>')
    parts.append(
        '<circle class="bead mover" r="3" cy="224">'
        '<animate attributeName="cx" values="28;28;248;248;28" keyTimes="0;0.35;0.5;0.85;1" dur="8s" repeatCount="indefinite"/>'
        "</circle>"
    )
    block(20, 210, 260, 240, "paths")
    return "\n      ".join(parts)


def card(i: int, index: str, title: str, stat: str, sub: str, diagram: str, notes: list[tuple[str, str]]) -> str:
    x = 20 + i * 294
    head = "\n      ".join(
        [
            text(18, 36, index, "index", 12, "mono"),
            text(18, 72, title, "title", 22, "serif"),
            text(18, 118, stat, "stat", 28, "serif"),
            text(18, 146, sub, "note", 12, "mono"),
        ]
    )
    body = "\n      ".join(
        text(18, 328 + 28 * k, line, kind, 16 if kind == "sandnote" else 12, "serif" if kind == "sandnote" else "mono")
        for k, (kind, line) in enumerate(notes)
    )
    block(250, 16, 278, 448, "card edge")
    assert_clear(title)
    return f'''<g transform="translate({x} 56)">
      <rect width="278" height="448" rx="18" fill="{PANEL}" stroke="{LINE}"/>
      {head}
      {diagram}
      {body}
    </g>'''


def pieces(facts: dict[str, str]) -> str:
    reset_layout()
    width, height = 1200, 560
    cards = "\n    ".join(
        [
            card(
                0,
                "01",
                "Lesson",
                "40",
                "rooms",
                chapter_marks(),
                [
                    ("note", "eight rooms each"),
                    ("note", "five chapters"),
                    ("sandnote", "not a grade"),
                ],
            ),
            card(
                1,
                "02",
                "Count",
                f"{facts['building']}%",
                "whole building",
                count_bars(facts),
                [
                    ("note", f"floor median {facts['floor']}%"),
                    ("note", "32 of 33 lighter"),
                    ("sandnote", "does not calculate"),
                ],
            ),
            card(
                2,
                "03",
                "Courses",
                "16",
                "taught",
                joint(),
                [
                    ("note", "foundations and Python"),
                    ("note", "through specialisation"),
                    ("sandnote", "not a certificate"),
                ],
            ),
            card(
                3,
                "04",
                "Paths",
                "12",
                "available",
                path_dots(),
                [
                    ("note", "01 and 02 to begin"),
                    ("note", "none left planned"),
                    ("sandnote", "a name is not a course"),
                ],
            ),
        ]
    )
    play = (
        '<circle class="mover" r="3.2" cy="48" fill="#9fd8dc">'
        '<animate attributeName="cx" dur="16s" repeatCount="indefinite" '
        'values="159;159;453;453;747;747;1041;1041;159" '
        'keyTimes="0;0.20;0.26;0.45;0.51;0.70;0.76;0.95;1"/>'
        "</circle>"
    )
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
  <title>Four pieces. Forty rooms in five chapters. The whole-building median is {facts["building"]} percent and the floor median is {facts["floor"]} percent. Sixteen taught courses are open. Pathways 01 and 02 are available to begin. All twelve pathways are available.</title>
  <desc>{COURSE_TITLE}, Python for Engineering and Scientific Computing, Engineering Mathematics I, Linear Algebra and Numerical Methods for Engineers, Engineering Statics and Structural Mechanics I, Computational Geometry and Parametric Modelling for Engineers, Finite Element Methods from First Principles, Computational Structural Simulation with CalculiX and OpenSeesPy, Structural Dynamics and Earthquake Engineering, Shell Mechanics, Form-Finding and Structural Stability, Computational Materials and Constitutive Modelling, Engineering Optimisation and Uncertainty Quantification, Sustainable Engineering and Carbon Assessment, Research Software and Reproducibility, Scientific Research and Publication, and Advanced Research Specialisations are the taught courses. The count is the ShellBench base case and does not calculate a building. 32 of 33 buildings are lighter. Pathways 01 and 02 are available to begin. All twelve pathways are available. No pathway is in development.</desc>
  {defs(width, height)}
  <style>{style()}</style>
  {chrome(width, height)}
    <circle class="live" cx="36" cy="36" r="3.2"/>
    <text class="eye" x="48" y="40">FOUR PIECES</text>
    {play}
    {cards}
  </g>
  {frame(width, height)}
</svg>
'''


def limits(facts: dict[str, str]) -> str:
    reset_layout()
    width, height = 1200, 460
    lines = [
        "A cleared room stays in this browser. It is not a grade.",
        "Thickness is a teaching model, not a finite-element analysis.",
        "The count reads stored marks. It does not calculate.",
        "Not a life-cycle total. Not a seismic-safety claim.",
        "Diagrid, ribs, and ShellForm are not lessons yet.",
        "All twelve pathways are available.",
    ]
    left = "\n      ".join(text(56, 118 + 42 * i, line, "sandnote", 16, "serif") for i, line in enumerate(lines))
    checks = [
        ("01", "node --test", "rooms, homepage, boards"),
        ("02", "make_readme_boards.py", "redraws these three boards"),
        ("03", "python -m http.server", "Academy at the printed address"),
    ]
    right = "\n      ".join(
        text(800, 150 + 78 * i, f"{index}  {name}", "note", 12, "mono")
        + text(800, 174 + 78 * i, job, "label", 11, "mono")
        for i, (index, name, job) in enumerate(checks)
    )
    assert_clear("limits")
    building = facts["building"]
    floor = facts["floor"]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img">
  <title>Six limits. A cleared room is not a grade. Thickness is not a finite-element analysis. The count does not calculate, and it is not a life-cycle total. Diagrid, ribs, and ShellForm are not lessons. All twelve pathways are available. Publication is not offered, and the studies are not rerun.</title>
  <desc>The quoted count remains {building} percent for the whole building and {floor} percent for the floor, in 32 of 33 buildings. The count is A1-A3 material at screening level. It is not a seismic-safety claim.</desc>
  {defs(width, height)}
  <style>{style()}</style>
  {chrome(width, height)}
    <circle class="live" cx="36" cy="36" r="3.2"/>
    <text class="eye" x="48" y="40">LIMITS</text>
    <text class="eye" x="792" y="78">RUN</text>
    <rect x="28" y="86" width="720" height="340" rx="18" fill="{PANEL}" stroke="{LINE}"/>
    <rect x="768" y="86" width="404" height="340" rx="18" fill="{PANEL}" stroke="{LINE}"/>
    <path class="sandline" d="M44 112 V400"/>
    <path class="sandmove mover" d="M44 112 V400"/>
    {left}
    {right}
    <circle class="mover" r="3.2" cx="788" fill="#9fd8dc">
      <animate attributeName="cy" dur="9s" repeatCount="indefinite"
        values="146;146;224;224;302;302;146"
        keyTimes="0;0.24;0.34;0.58;0.68;0.92;1"/>
    </circle>
  </g>
  {frame(width, height)}
</svg>
'''


def reject(name: str, svg: str) -> None:
    if "\u2014" in svg or "\u2013" in svg:
        raise SystemExit(f"{name} contains a dash")
    lowered = svg.lower()
    for word in HYPE:
        if word in lowered:
            raise SystemExit(f"{name} contains {word}")
    try:
        ET.fromstring(svg)
    except ET.ParseError as exc:
        raise SystemExit(f"{name} is not XML: {exc}") from exc


def main() -> None:
    facts = load()
    boards = {
        "hero.svg": hero(facts),
        "pieces.svg": pieces(facts),
        "limits.svg": limits(facts),
    }
    joined = "\n".join(boards.values())
    required = (
        facts["building"],
        facts["floor"],
        facts["quoted"],
        "32 of 33",
        "Not a life-cycle total.",
        "does not calculate",
        "prefers-reduced-motion",
        COURSE_TITLE,
        "ShellBench",
        "All twelve pathways are available",
        "Sixteen taught courses",
        "not a finite-element analysis",
    )
    missing = [item for item in required if item not in joined]
    if missing:
        raise SystemExit("missing locked strings: " + ", ".join(missing))
    # The thickness constant stays in the lesson. The board states the limit, not a new number.
    if "k = 16" in joined:
        raise SystemExit("the boards must not invent a thickness constant beside the drawing")
    ASSETS.mkdir(exist_ok=True)
    for name, svg in boards.items():
        reject(name, svg)
        (ASSETS / name).write_text(svg, encoding="utf-8", newline="\n")
    stale = ASSETS / "readme_board.svg"
    if stale.exists():
        stale.unlink()
    print("wrote", ", ".join(boards))


if __name__ == "__main__":
    main()
