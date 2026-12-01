# scripts/make_readme_boards.py
"""Draw the README board from the lesson in src/rooms.js.

The numbers on the board are the count marks, rounded the way the room
sentences round them. Nothing here edits the lesson.

Run: python scripts/make_readme_boards.py
"""

from __future__ import annotations

import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROOMS = ROOT / "src" / "rooms.js"
OUT = ROOT / "assets" / "readme_board.svg"

BG = "#09090a"
INK = "#ecebe8"
MUTED = "#8d8c88"
FAINT = "#6b6a66"
RULE = "#222225"
RULE_STRONG = "#34343a"
SAND = "#c6b59a"
ACCENT = "#22d3ee"
ACCENT_INK = "#67e3f5"

W, H = 1200, 520
CHAPTERS = ("arrows", "members", "shape", "thickness", "count")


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
    text = ROOMS.read_text(encoding="utf-8")
    chapters = re.search(r"export const chapters = \[(.*?)\];", text, re.S)
    if not chapters:
        raise SystemExit("chapters array missing")
    ids = re.findall(r'id: "([^"]+)"', chapters.group(1))
    if tuple(ids) != CHAPTERS:
        raise SystemExit(f"chapter order changed: {ids}")
    rooms = _rooms(text)
    per = {name: 0 for name in CHAPTERS}
    for _id, chapter, _body in rooms:
        if chapter not in per:
            raise SystemExit(f"unknown chapter {_id}")
        per[chapter] += 1
    if any(count != 8 for count in per.values()):
        raise SystemExit(f"rooms per chapter drifted: {per}")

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
    return {"floor": floor, "building": building, "quoted": quoted}


def build(facts: dict[str, str]) -> str:
    floor = float(facts["floor"])
    building = float(facts["building"])
    bar = 132.0
    floor_h = bar
    building_h = bar * building / floor

    css = f"""
    text {{ font-family: "Segoe UI", system-ui, sans-serif; }}
    .kicker {{ font-size: 12px; font-weight: 600; letter-spacing: 1.6px; fill: {MUTED}; }}
    .big {{ font-size: 68px; font-weight: 600; fill: {INK}; letter-spacing: -1.8px; }}
    .sub {{ font-size: 16px; fill: {MUTED}; }}
    .row {{ font-size: 15px; fill: {INK}; }}
    .faint {{ font-size: 12px; fill: {FAINT}; }}
    .sand {{ font-size: 13px; fill: {SAND}; }}
    .ground {{ fill: none; stroke: {RULE_STRONG}; stroke-width: 1; }}
    .quiet {{ fill: none; stroke: {MUTED}; stroke-width: 1.6; stroke-linecap: round; }}
    .ink {{ fill: none; stroke: {INK}; stroke-width: 1.8; stroke-linecap: round; }}
    .edge {{ fill: none; stroke: {ACCENT}; stroke-width: 1.8; stroke-linecap: round; }}
    .runner {{ fill: none; stroke: {ACCENT_INK}; stroke-width: 2.2; stroke-linecap: round;
      stroke-dasharray: 14 180; opacity: 0; animation: run 5.2s linear infinite backwards; }}
    .trace {{ fill: none; stroke: {RULE_STRONG}; stroke-width: 1; stroke-dasharray: 10 90;
      animation: march 9s linear infinite; }}
    @keyframes run {{
      0% {{ opacity: 0; stroke-dashoffset: 0; }}
      12% {{ opacity: 1; }}
      88% {{ opacity: 1; }}
      100% {{ opacity: 0; stroke-dashoffset: -194; }}
    }}
    @keyframes march {{ to {{ stroke-dashoffset: -100; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .runner, .trace {{ animation: none; }}
      .runner, .bead {{ opacity: 0; }}
    }}
    """
    if "opacity: 0" not in css.split(".runner {", 1)[1].split("}", 1)[0]:
        raise SystemExit("the runner can paint before it starts")

    arch = "M760 308 Q830 148 900 308"
    arrow = "M500 158 L566 236"
    rope = "M628 168 Q690 274 752 168"
    base = 316
    deck_y = 196

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">
  <title>Studio. The last room quotes a whole-building cut of {facts["building"]} percent. The floor cut is {facts["floor"]} percent, and 32 of 33 buildings are lighter.</title>
  <desc>Five drawings, one per chapter. The two bars are the floor cut and the shorter whole-building cut. Both are rounded from the marks in src/rooms.js. A life-cycle total is not in these rooms.</desc>
  <style>{css}</style>
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <path class="trace" pathLength="100" d="M24 24 H1176 V496 H24 Z"/>
  <circle class="live" cx="40" cy="58" r="3.5" fill="{ACCENT}">
    <animate attributeName="opacity" values="1;0.25;1" dur="2.4s" repeatCount="indefinite"/>
  </circle>
  <text class="kicker" x="52" y="62">STUDIO</text>
  <text class="big" x="36" y="164">{facts["building"]}%</text>
  <text class="sub" x="40" y="198">whole-building median, quoted</text>
  <text class="row" x="40" y="252">Floor median {facts["floor"]}%</text>
  <text class="row" x="40" y="278">32 of 33 lighter</text>
  <text class="row" x="40" y="304">40 rooms, five chapters</text>
  <text class="sand" x="40" y="356">Not a life-cycle total.</text>
  <text class="faint" x="40" y="392">{facts["quoted"]}% is that median to one decimal.</text>
  <text class="faint" x="40" y="414">The count is the ShellBench base case.</text>
  <text class="faint" x="40" y="468">src/rooms.js</text>
  <path class="ground" d="M488 {base} H1160"/>
  <path class="edge" d="{arrow}"/>
  <polygon points="566,236 548,232 556,218" fill="{ACCENT}"/>
  <circle cx="586" cy="258" r="15" fill="none" stroke="{ACCENT}" stroke-width="1.6"/>
  <circle cx="586" cy="258" r="2.5" fill="{INK}"/>
  <text class="kicker" x="508" y="348">ARROWS</text>
  <rect x="624" y="160" width="8" height="8" fill="{INK}"/>
  <rect x="744" y="160" width="8" height="8" fill="{INK}"/>
  <path class="quiet" d="{rope}"/>
  <text class="kicker" x="636" y="348">MEMBERS</text>
  <path class="ink" d="{arch}"/>
  <path class="runner" pathLength="194" d="{arch}"/>
  <rect x="752" y="{base - 8}" width="8" height="8" fill="{INK}"/>
  <rect x="892" y="{base - 8}" width="8" height="8" fill="{INK}"/>
  <circle class="bead" r="3.2" fill="{ACCENT}">
    <animateMotion dur="9s" repeatCount="indefinite" path="{arch}"/>
  </circle>
  <text class="kicker" x="792" y="348">SHAPE</text>
  <rect x="928" y="{deck_y}" width="112" height="14" fill="none" stroke="{MUTED}" stroke-width="1.6"/>
  <rect x="972" y="{deck_y + 14}" width="24" height="46" fill="none" stroke="{ACCENT}" stroke-width="1.6"/>
  <text class="kicker" x="936" y="348">THICKNESS</text>
  <rect x="1064" y="{base - floor_h:.1f}" width="26" height="{floor_h:.1f}" fill="none" stroke="{MUTED}" stroke-width="1.6"/>
  <rect x="1112" y="{base - building_h:.1f}" width="26" height="{building_h:.1f}" fill="none" stroke="{ACCENT}" stroke-width="1.6"/>
  <text class="faint" x="1048" y="{base - floor_h - 18:.1f}">{facts["floor"]}%</text>
  <text class="faint" x="1096" y="{base - building_h - 18:.1f}">{facts["building"]}%</text>
  <text class="kicker" x="1072" y="348">COUNT</text>
  <text class="faint" x="488" y="430">The tall bar is the floor cut. The short bar is the building.</text>
</svg>
"""
    if "\u2014" in svg or "\u2013" in svg:
        raise SystemExit("dash in the board")
    if facts["building"] not in svg or facts["floor"] not in svg or "32 of 33" not in svg:
        raise SystemExit("the board dropped a quoted figure")
    if "Not a life-cycle total." not in svg:
        raise SystemExit("the limit line dropped off the board")
    ET.fromstring(svg)
    return svg


def main() -> None:
    svg = build(load())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8", newline="\n")
    print(OUT)


if __name__ == "__main__":
    main()
