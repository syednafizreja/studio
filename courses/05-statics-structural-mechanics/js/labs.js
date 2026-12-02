/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 05. These functions are JavaScript.
   They do not run Python. A member drawn here is not a building. */

import {
  BEAM_L_M,
  deflectionDownM,
  formatNumber,
  momentPointNm,
  momentUdlNm,
  shearPointN,
  shearUdlN,
  snapshot,
} from "./statics.js";

const NS = "http://www.w3.org/2000/svg";
const INK = "#ecebe8";
const CYAN = "#22d3ee";
const SAND = "#c6b59a";
const GREY = "#9aa3ab";
const RULE = "#222225";

function el(name, attrs) {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
  return node;
}

function clear(svg) {
  while (svg.firstChild) svg.removeChild(svg.firstChild);
}

function text(svg, x, y, value, fill = INK, size = 14) {
  const node = el("text", { x, y, fill, "font-size": size, "font-family": "Geist, ui-monospace, sans-serif" });
  node.textContent = value;
  svg.append(node);
  return node;
}

function line(svg, x1, y1, x2, y2, stroke = INK, width = 2) {
  svg.append(el("line", { x1, y1, x2, y2, stroke, "stroke-width": width }));
}

function say(value) {
  const node = document.querySelector("#readout");
  if (node) node.textContent = value;
}

function root() {
  const svg = document.querySelector("#plot");
  if (!svg) throw new Error("This laboratory has no picture.");
  clear(svg);
  return svg;
}

function readNumber(id, fallback) {
  const node = document.querySelector(id);
  if (!node) return fallback;
  const value = Number(node.value);
  if (!Number.isFinite(value)) throw new Error("A control is not a finite number.");
  return value;
}

function drawSupports(svg) {
  const values = snapshot();
  const y = 150;
  line(svg, 40, y, 600, y, GREY, 3);
  text(svg, 70, 40, "Roller: one force, normal to the surface", CYAN, 14);
  text(svg, 70, 70, "Pin: two forces in the plane", INK, 14);
  text(svg, 70, 100, "Fixed: two forces and one moment", SAND, 14);
  line(svg, 80, y, 80, y + 28, CYAN, 2);
  svg.append(el("circle", { cx: 80, cy: y + 40, r: 10, fill: "none", stroke: CYAN }));
  text(svg, 60, y + 70, "roller", CYAN, 12);
  line(svg, 280, y, 280, y + 36, INK, 2);
  line(svg, 260, y + 36, 300, y + 36, INK, 2);
  text(svg, 260, y + 70, "pin", INK, 12);
  line(svg, 480, y, 480, y + 36, SAND, 2);
  line(svg, 456, y + 36, 504, y + 36, SAND, 2);
  svg.append(el("path", { d: "M468 188 A16 16 0 0 1 492 188", fill: "none", stroke: SAND, "stroke-width": 2 }));
  text(svg, 460, y + 70, "fixed", SAND, 12);
  say(`Classroom beam: pin reaction ${formatNumber(values.reaction_left_kN, 0)} kN up, roller reaction ${formatNumber(values.reaction_right_kN, 0)} kN up. A horizontal roller surface gives a vertical reaction.`);
}

function drawBeam(svg, withLoad) {
  const y = 120;
  line(svg, 80, y, 560, y, INK, 4);
  line(svg, 80, y, 80, y + 36, CYAN, 2);
  line(svg, 64, y + 36, 96, y + 36, CYAN, 2);
  svg.append(el("circle", { cx: 560, cy: y + 28, r: 12, fill: "none", stroke: CYAN }));
  line(svg, 560, y, 560, y + 16, CYAN, 2);
  text(svg, 64, y + 64, "A pin", CYAN, 12);
  text(svg, 530, y + 64, "B roller", CYAN, 12);
  if (withLoad) {
    line(svg, 240, 40, 240, y - 8, SAND, 2);
    svg.append(el("path", { d: "M232 100 l8 12 l8 -12", fill: "none", stroke: SAND, "stroke-width": 2 }));
    text(svg, 196, 32, "12 kN down at 2 m", SAND, 13);
    text(svg, 48, 200, "8 kN up", CYAN, 13);
    text(svg, 500, 200, "4 kN up", CYAN, 13);
  }
  text(svg, 250, y - 16, "6 m", GREY, 13);
}

function drawFbd(svg) {
  drawBeam(svg, true);
  say("Free body: the beam alone. The pin and the roller are replaced by the forces they can exert. The 12 kN is an applied load, not a reaction.");
}

function drawEquilibrium(svg) {
  drawBeam(svg, true);
  const values = snapshot();
  say(`Sum of vertical forces: ${formatNumber(values.reaction_left_kN, 0)} + ${formatNumber(values.reaction_right_kN, 0)} - 12 = ${formatNumber(values.force_residual_N / 1000, 0)} kN. Moment about A: 6 * 4 - 12 * 2 = ${formatNumber(values.moment_residual_Nm / 1000, 0)} kN m.`);
}

function drawDistributed(svg) {
  const y = 140;
  line(svg, 80, y, 560, y, INK, 4);
  for (let i = 0; i < 13; i += 1) {
    const x = 90 + i * 36;
    line(svg, x, 70, x, y - 6, SAND, 1.5);
  }
  line(svg, 90, 70, 522, 70, SAND, 1.5);
  text(svg, 230, 56, "4 kN/m downward", SAND, 14);
  text(svg, 40, 210, "12 kN", CYAN, 14);
  text(svg, 520, 210, "12 kN", CYAN, 14);
  say("Resultant of the uniform load is 4 kN/m times 6 m = 24 kN, acting at midspan. Each reaction is 12 kN. Peak sagging moment is 18 kN m.");
}

function drawTruss(svg, cut) {
  const a = [80, 200];
  const b = [520, 200];
  const c = [300, 60];
  line(svg, a[0], a[1], b[0], b[1], INK, 3);
  line(svg, a[0], a[1], c[0], c[1], CYAN, 3);
  line(svg, b[0], b[1], c[0], c[1], CYAN, 3);
  for (const [x, y] of [a, b, c]) svg.append(el("circle", { cx: x, cy: y, r: 5, fill: INK }));
  text(svg, 60, 224, "A", INK, 14);
  text(svg, 528, 224, "B", INK, 14);
  text(svg, 288, 48, "C", INK, 14);
  text(svg, 250, 236, "AB 4.5 kN tension", INK, 13);
  text(svg, 120, 120, "7.5 kN compression", CYAN, 13);
  text(svg, 340, 120, "7.5 kN compression", CYAN, 13);
  line(svg, 300, 36, 300, 70, SAND, 2);
  text(svg, 312, 40, "12 kN", SAND, 13);
  if (cut) {
    line(svg, 180, 40, 220, 230, SAND, 1.5);
    text(svg, 150, 36, "section", SAND, 12);
  }
  say(cut
    ? "The cut isolates joint A. Vertical equilibrium gives 7.5 kN compression in the rafter. Horizontal equilibrium gives 4.5 kN tension in the chord."
    : "Joint C: two equal rafters at sin theta = 4/5. Each carries 7.5 kN compression. The bottom chord carries 4.5 kN tension.");
}

function drawDiagrams(svg) {
  const x0 = 60;
  const scale = 80;
  const shearBase = 90;
  const momentBase = 220;
  line(svg, x0, shearBase, x0 + 6 * scale, shearBase, RULE, 1);
  line(svg, x0, momentBase, x0 + 6 * scale, momentBase, RULE, 1);
  let d = `M ${x0} ${shearBase - 8 * 4}`;
  d += ` L ${x0 + 2 * scale} ${shearBase - 8 * 4}`;
  d += ` L ${x0 + 2 * scale} ${shearBase - -4 * 4}`;
  d += ` L ${x0 + 6 * scale} ${shearBase - -4 * 4}`;
  svg.append(el("path", { d, fill: "none", stroke: CYAN, "stroke-width": 2 }));
  let m = `M ${x0} ${momentBase}`;
  for (let i = 0; i <= 24; i += 1) {
    const x = (i / 24) * 6;
    const moment = momentPointNm(x) / 1000;
    m += ` L ${x0 + x * scale} ${momentBase - moment * 3}`;
  }
  svg.append(el("path", { d: m, fill: "none", stroke: SAND, "stroke-width": 2 }));
  text(svg, x0, 24, "Cyan shear, kN. Sand moment, kN m. Sagging moment is positive.", GREY, 13);
  const x = readNumber("#station", 2);
  const side = x <= 2 ? "left" : "right";
  const shear = shearPointN(Math.min(Math.max(x, 0), 6), side) / 1000;
  const moment = momentPointNm(Math.min(Math.max(x, 0), 6)) / 1000;
  say(`Station x = ${formatNumber(x, 2)} m. Shear ${formatNumber(shear, 2)} kN. Moment ${formatNumber(moment, 2)} kN m. At the 12 kN load the shear jumps by 12 kN and the moment does not jump.`);
}

function drawFrame(svg) {
  line(svg, 120, 60, 120, 200, GREY, 2);
  line(svg, 120, 200, 420, 200, INK, 4);
  line(svg, 120, 60, 420, 200, CYAN, 3);
  svg.append(el("circle", { cx: 120, cy: 200, r: 5, fill: INK }));
  svg.append(el("circle", { cx: 120, cy: 60, r: 5, fill: CYAN }));
  svg.append(el("circle", { cx: 420, cy: 200, r: 5, fill: SAND }));
  text(svg, 90, 216, "A", INK, 14);
  text(svg, 90, 52, "C", CYAN, 14);
  text(svg, 430, 216, "B  12 kN", SAND, 14);
  text(svg, 200, 230, "boom 16 kN compression", INK, 13);
  text(svg, 180, 120, "tie 20 kN tension", CYAN, 13);
  say("The tie is a two-force member. Vertical equilibrium at B gives 20 kN tension. The boom then carries 16 kN compression. Pin A has no vertical reaction.");
}

function drawAxial(svg) {
  svg.append(el("rect", { x: 160, y: 110, width: 320, height: 36, fill: "none", stroke: INK, "stroke-width": 2 }));
  line(svg, 120, 128, 160, 128, SAND, 2);
  line(svg, 480, 128, 520, 128, CYAN, 2);
  text(svg, 250, 96, "40 kN tension", INK, 14);
  text(svg, 200, 180, "80 MPa, 0.8 mm extension", CYAN, 14);
  say("Stress is force over area: 40 kN / 500 mm2 = 80 MPa. Extension is N L / (A E) = 0.8 mm. The bar is prismatic, centric, and linear elastic.");
}

function drawSection(svg) {
  svg.append(el("rect", { x: 250, y: 40, width: 80, height: 200, fill: "none", stroke: INK, "stroke-width": 2 }));
  line(svg, 230, 140, 350, 140, CYAN, 1.5);
  text(svg, 360, 144, "centroid", CYAN, 13);
  text(svg, 180, 30, "50 mm wide, 200 mm deep", GREY, 13);
  say("I = b h^3 / 12 = 1/30000 m^4 about the centroidal axis drawn in cyan. Area is 0.01 m2. This is a teaching rectangle, not a rolled catalogue section.");
}

function drawBending(svg) {
  line(svg, 180, 40, 180, 240, GREY, 1);
  line(svg, 180, 140, 420, 40, SAND, 2);
  line(svg, 180, 140, 420, 240, CYAN, 2);
  text(svg, 430, 44, "48 MPa compression", SAND, 13);
  text(svg, 430, 244, "48 MPa tension", CYAN, 13);
  text(svg, 188, 136, "0", GREY, 12);
  say("At the 16 kN m sagging moment, the top fibre is at 48 MPa compression and the bottom fibre is at 48 MPa tension. The neutral axis is unstressed by bending. This is not an allowable stress.");
}

function drawDeflection(svg) {
  const x0 = 60;
  const y0 = 80;
  const scaleX = 86;
  let d = "";
  for (let i = 0; i <= 30; i += 1) {
    const x = (i / 30) * BEAM_L_M;
    const v = deflectionDownM(x) * 1000;
    const px = x0 + x * scaleX;
    const py = y0 + v * 18;
    d += i === 0 ? `M ${px} ${py}` : ` L ${px} ${py}`;
  }
  line(svg, x0, y0, x0 + 6 * scaleX, y0, RULE, 1);
  svg.append(el("path", { d, fill: "none", stroke: CYAN, "stroke-width": 2 }));
  text(svg, x0, 250, "Downward displacement, magnified. 6.4 mm under the load.", GREY, 13);
  const values = snapshot();
  say(`Under the 12 kN load the beam moves ${formatNumber(values.deflection_at_load_mm, 1)} mm downward. At 4 m it moves ${formatNumber(values.deflection_at_4m_mm, 1)} mm downward. Euler-Bernoulli, constant EI, small slope.`);
}

const DRAW = {
  supports: drawSupports,
  fbd: drawFbd,
  equilibrium: drawEquilibrium,
  distributed: drawDistributed,
  joints: (svg) => drawTruss(svg, false),
  sections: (svg) => drawTruss(svg, true),
  "shear-moment": drawDiagrams,
  frame: drawFrame,
  axial: drawAxial,
  section: drawSection,
  bending: drawBending,
  deflection: drawDeflection,
};

function paint() {
  const name = document.body.dataset.lab;
  const draw = DRAW[name];
  if (!draw) throw new Error("This laboratory has no drawing.");
  draw(root());
}

function boot() {
  paint();
  document.querySelectorAll("input, select").forEach((node) => {
    node.addEventListener("input", () => {
      try {
        paint();
      } catch (error) {
        say(error.message);
      }
    });
  });
}

if (typeof document !== "undefined") boot();
