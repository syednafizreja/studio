/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 05. These functions are JavaScript.
   They do not run Python. A member drawn here is not a building. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  BEAM_A_M,
  BEAM_L_M,
  axialBar,
  beamReactions,
  bendingStressPa,
  bracket,
  cantileverTipDownM,
  DEPTH_M,
  deflectionDownM,
  eulerLoadN,
  formatNumber,
  momentPointNm,
  momentUdlNm,
  shearPointN,
  secondMomentM4,
  sectionAreaM2,
  shearUdlN,
  slendernessRatio,
  torsionShearPa,
  truss,
  twistRad,
  WIDTH_M,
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

function clamped(id, fallback, min, max) {
  return Math.min(max, Math.max(min, readNumber(id, fallback)));
}

function drawSupports(svg) {
  const loadKn = clamped("#load", 12, 0, 24);
  const [leftN, rightN] = beamReactions(loadKn * 1000, BEAM_L_M, BEAM_A_M);
  const left = leftN / 1000;
  const right = rightN / 1000;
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
  say(`A ${formatNumber(loadKn, 1)} kN load at 2 m on the 6 m beam. Pin ${formatNumber(left, 2)} kN up. Roller ${formatNumber(right, 2)} kN up. At 12 kN those are 8 kN and 4 kN. A horizontal roller surface gives a vertical reaction. The fixed support can also hold a moment.`);
}

function drawBeam(svg, withLoad) {
  const y = 120;
  const loadKn = withLoad ? clamped("#load", 12, 0, 24) : 0;
  const [leftN, rightN] = beamReactions(loadKn * 1000, BEAM_L_M, BEAM_A_M);
  const left = leftN / 1000;
  const right = rightN / 1000;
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
    text(svg, 180, 32, `${formatNumber(loadKn, 1)} kN down at 2 m`, SAND, 13);
    text(svg, 48, 200, `${formatNumber(left, 2)} kN up`, CYAN, 13);
    text(svg, 480, 200, `${formatNumber(right, 2)} kN up`, CYAN, 13);
  }
  text(svg, 250, y - 16, "6 m", GREY, 13);
  return { loadKn, left, right };
}

function drawFbd(svg) {
  const beam = drawBeam(svg, true);
  say(`Free body: the beam alone. The pin and the roller are replaced by ${formatNumber(beam.left, 2)} kN and ${formatNumber(beam.right, 2)} kN. The ${formatNumber(beam.loadKn, 1)} kN is an applied load, not a reaction. At 12 kN the reactions are 8 kN and 4 kN.`);
}

function drawEquilibrium(svg) {
  const beam = drawBeam(svg, true);
  const vertical = beam.left + beam.right - beam.loadKn;
  const moment = beam.right * BEAM_L_M - beam.loadKn * BEAM_A_M;
  say(`Sum of vertical forces: ${formatNumber(beam.left, 2)} + ${formatNumber(beam.right, 2)} - ${formatNumber(beam.loadKn, 1)} = ${formatNumber(vertical, 2)} kN. Moment about A: ${formatNumber(BEAM_L_M, 0)} * ${formatNumber(beam.right, 2)} - ${formatNumber(beam.loadKn, 1)} * ${formatNumber(BEAM_A_M, 0)} = ${formatNumber(moment, 2)} kN m. A zero residual checks these equations. It is not evidence that a member is safe.`);
}

function drawDistributed(svg) {
  const place = Math.min(5.5, Math.max(0.5, readNumber("#place", 2)));
  const [left, right] = beamReactions(12000, 6, place);
  const y = 150;
  line(svg, 80, y, 560, y, INK, 4);
  const xLoad = 80 + (place / 6) * 480;
  line(svg, xLoad, 70, xLoad, y - 8, SAND, 2);
  text(svg, xLoad - 24, 58, "12 kN", SAND, 14);
  text(svg, 40, 210, `${formatNumber(left / 1000, 2)} kN`, CYAN, 14);
  text(svg, 500, 210, `${formatNumber(right / 1000, 2)} kN`, CYAN, 14);
  say(`Point load at ${formatNumber(place, 2)} m. Left reaction ${formatNumber(left / 1000, 2)} kN. Right reaction ${formatNumber(right / 1000, 2)} kN. Separate uniform case: 4 kN/m times 6 m is 24 kN at midspan, so each reaction is 12 kN and the peak sagging moment is 18 kN m.`);
}

function drawTruss(svg, cut) {
  const apex = clamped("#apex", 12, 0, 24);
  const model = truss();
  const scale = apex / 12;
  const rafter = Math.abs(model.rafterN) * scale / 1000;
  const chord = model.chordN * scale / 1000;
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
  text(svg, 220, 236, `AB ${formatNumber(chord, 2)} kN tension`, INK, 13);
  text(svg, 100, 120, `${formatNumber(rafter, 2)} kN compression`, CYAN, 13);
  text(svg, 340, 120, `${formatNumber(rafter, 2)} kN compression`, CYAN, 13);
  line(svg, 300, 36, 300, 70, SAND, 2);
  text(svg, 312, 40, `${formatNumber(apex, 1)} kN`, SAND, 13);
  if (cut) {
    line(svg, 180, 40, 220, 230, SAND, 1.5);
    text(svg, 150, 36, "section", SAND, 12);
  }
  say(cut
    ? `The cut isolates joint A. Vertical equilibrium gives ${formatNumber(rafter, 2)} kN compression in the rafter. Horizontal equilibrium gives ${formatNumber(chord, 2)} kN tension in the chord. At 12 kN those are 7.5 kN and 4.5 kN.`
    : `Joint C: two equal rafters at sin theta = 4/5. Each carries ${formatNumber(rafter, 2)} kN compression. The bottom chord carries ${formatNumber(chord, 2)} kN tension. At 12 kN those are 7.5 kN and 4.5 kN.`);
}

function drawDiagrams(svg) {
  const loadKn = clamped("#load", 12, 0, 24);
  const loadN = loadKn * 1000;
  const x0 = 60;
  const scale = 80;
  const shearBase = 90;
  const momentBase = 220;
  const place = BEAM_A_M;
  const shearLeft = shearPointN(place, "left", loadN) / 1000;
  const shearRight = shearPointN(place, "right", loadN) / 1000;
  line(svg, x0, shearBase, x0 + 6 * scale, shearBase, RULE, 1);
  line(svg, x0, momentBase, x0 + 6 * scale, momentBase, RULE, 1);
  let d = `M ${x0} ${shearBase - shearLeft * 3}`;
  d += ` L ${x0 + place * scale} ${shearBase - shearLeft * 3}`;
  d += ` L ${x0 + place * scale} ${shearBase - shearRight * 3}`;
  d += ` L ${x0 + 6 * scale} ${shearBase - shearRight * 3}`;
  svg.append(el("path", { d, fill: "none", stroke: CYAN, "stroke-width": 2 }));
  let m = `M ${x0} ${momentBase}`;
  for (let i = 0; i <= 24; i += 1) {
    const x = (i / 24) * BEAM_L_M;
    const moment = momentPointNm(x, loadN) / 1000;
    m += ` L ${x0 + x * scale} ${momentBase - moment * 2}`;
  }
  svg.append(el("path", { d: m, fill: "none", stroke: SAND, "stroke-width": 2 }));
  const station = Math.min(BEAM_L_M, Math.max(0, readNumber("#station", 2)));
  const sx = x0 + station * scale;
  line(svg, sx, 36, sx, 250, GREY, 1);
  text(svg, x0, 24, "Cyan shear, kN. Sand moment, kN m. The grey line is the station.", GREY, 13);
  const side = station <= place ? "left" : "right";
  const shear = shearPointN(station, side, loadN) / 1000;
  const moment = momentPointNm(station, loadN) / 1000;
  say(`Load ${formatNumber(loadKn, 1)} kN at 2 m. Station x = ${formatNumber(station, 2)} m. Shear ${formatNumber(shear, 2)} kN. Moment ${formatNumber(moment, 2)} kN m. At 12 kN the shear is 8 kN on the left of the load and -4 kN on the right. The shear jumps by the load. The moment does not jump.`);
}

function drawFrame(svg) {
  const loadKn = clamped("#load", 12, 0, 24);
  const model = bracket();
  const scale = loadKn / 12;
  const tie = model.tieN * scale / 1000;
  const boom = Math.abs(model.boomN) * scale / 1000;
  line(svg, 120, 60, 120, 200, GREY, 2);
  line(svg, 120, 200, 420, 200, INK, 4);
  line(svg, 120, 60, 420, 200, CYAN, 3);
  svg.append(el("circle", { cx: 120, cy: 200, r: 5, fill: INK }));
  svg.append(el("circle", { cx: 120, cy: 60, r: 5, fill: CYAN }));
  svg.append(el("circle", { cx: 420, cy: 200, r: 5, fill: SAND }));
  text(svg, 90, 216, "A", INK, 14);
  text(svg, 90, 52, "C", CYAN, 14);
  text(svg, 430, 216, `B  ${formatNumber(loadKn, 1)} kN`, SAND, 14);
  text(svg, 180, 230, `boom ${formatNumber(boom, 2)} kN compression`, INK, 13);
  text(svg, 160, 120, `tie ${formatNumber(tie, 2)} kN tension`, CYAN, 13);
  say(`The tie is a two-force member. Vertical equilibrium at B gives ${formatNumber(tie, 2)} kN tension. The boom then carries ${formatNumber(boom, 2)} kN compression. At 12 kN those are 20 kN and 16 kN. Pin A has no vertical reaction.`);
}

function drawAxial(svg) {
  const forceKn = Math.min(80, Math.max(0, readNumber("#force", 40)));
  const bar = axialBar(forceKn * 1000);
  const stress = bar.stressPa / 1e6;
  const extension = bar.extensionM * 1000;
  svg.append(el("rect", { x: 160, y: 110, width: 320, height: 36, fill: "none", stroke: INK, "stroke-width": 2 }));
  line(svg, 120, 128, 160, 128, SAND, 2);
  line(svg, 480, 128, 520, 128, CYAN, 2);
  text(svg, 220, 96, `${formatNumber(forceKn, 0)} kN tension`, INK, 14);
  text(svg, 180, 180, `${formatNumber(stress, 1)} MPa, ${formatNumber(extension, 2)} mm extension`, CYAN, 14);
  say(`Stress is force over area: ${formatNumber(forceKn, 0)} kN on 500 mm2 is ${formatNumber(stress, 1)} MPa. Extension is N L / (A E) = ${formatNumber(extension, 2)} mm. At 40 kN the stress is 80 MPa and the extension is 0.80 mm. The bar is prismatic, centric, and linear elastic.`);
}

function drawSection(svg) {
  const depthMm = Math.min(400, Math.max(100, readNumber("#depth", 200)));
  const depthM = depthMm / 1000;
  const inertia = secondMomentM4(WIDTH_M, depthM);
  const area = sectionAreaM2(WIDTH_M, depthM);
  const height = 50 + (depthMm / 400) * 160;
  const top = 140 - height / 2;
  svg.append(el("rect", { x: 250, y: top, width: 80, height, fill: "none", stroke: INK, "stroke-width": 2 }));
  line(svg, 230, 140, 350, 140, CYAN, 1.5);
  text(svg, 360, 144, "centroid", CYAN, 13);
  text(svg, 40, 36, `${formatNumber(WIDTH_M * 1000, 0)} mm wide, ${formatNumber(depthMm, 0)} mm deep`, GREY, 14);
  text(svg, 40, 64, `I = ${formatNumber(inertia, 4)} m^4`, INK, 14);
  say(`I = b h^3 / 12 = ${formatNumber(inertia, 4)} m^4 about the centroidal axis drawn in cyan. At 200 mm deep, I is 1/30000 m^4. Area is ${formatNumber(area, 4)} m2. This is a teaching rectangle, not a rolled catalogue section.`);
}

function drawBending(svg) {
  const moment = Math.min(32, Math.max(0, readNumber("#moment", 16)));
  const top = bendingStressPa(moment * 1000, DEPTH_M / 2) / 1e6;
  const bottom = bendingStressPa(moment * 1000, -DEPTH_M / 2) / 1e6;
  const reach = Math.max(12, Math.min(150, Math.abs(top) * 2.4));
  svg.append(el("rect", { x: 48, y: 40, width: 36, height: 200, fill: "none", stroke: INK, "stroke-width": 2 }));
  line(svg, 40, 140, 96, 140, CYAN, 1.5);
  text(svg, 104, 48, "y = +0.1 m", GREY, 13);
  text(svg, 104, 144, "y = 0", CYAN, 13);
  text(svg, 104, 244, "y = -0.1 m", GREY, 13);
  line(svg, 250, 40, 250, 240, GREY, 1);
  line(svg, 250, 140, 250 + reach, 40, SAND, 2);
  line(svg, 250, 140, 250 + reach, 240, CYAN, 2);
  text(svg, 260 + reach, 44, `${formatNumber(Math.abs(top), 1)} MPa compression`, SAND, 13);
  text(svg, 260 + reach, 244, `${formatNumber(bottom, 1)} MPa tension`, CYAN, 13);
  text(svg, 250, 136, "0", GREY, 12);
  say(`Sagging moment ${formatNumber(moment, 1)} kN m on the 50 mm by 200 mm rectangle. Top fibre ${formatNumber(Math.abs(top), 1)} MPa compression. Bottom fibre ${formatNumber(bottom, 1)} MPa tension. At 16 kN m both outer fibres are 48 MPa. The neutral axis is unstressed by bending. This is not an allowable stress.`);
}

function drawDeflection(svg) {
  const loadKn = Math.min(24, Math.max(0, readNumber("#load", 12)));
  const loadN = loadKn * 1000;
  const x0 = 60;
  const y0 = 80;
  const scaleX = 86;
  let d = "";
  for (let i = 0; i <= 30; i += 1) {
    const x = (i / 30) * BEAM_L_M;
    const v = deflectionDownM(x, loadN) * 1000;
    const px = x0 + x * scaleX;
    const py = y0 + v * 18;
    d += i === 0 ? `M ${px} ${py}` : ` L ${px} ${py}`;
  }
  const under = deflectionDownM(BEAM_A_M, loadN) * 1000;
  const atFour = deflectionDownM(4, loadN) * 1000;
  line(svg, x0, y0, x0 + 6 * scaleX, y0, RULE, 1);
  svg.append(el("path", { d, fill: "none", stroke: CYAN, "stroke-width": 2 }));
  text(svg, x0, 250, `Downward displacement, magnified. ${formatNumber(under, 1)} mm under the load.`, GREY, 13);
  say(`Under the ${formatNumber(loadKn, 1)} kN load the beam moves ${formatNumber(under, 1)} mm downward. At 4 m it moves ${formatNumber(atFour, 1)} mm downward. At 12 kN those values are 6.4 mm and 5.6 mm. Euler-Bernoulli, constant EI, small slope.`);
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
  torsion: drawTorsion,
  buckling: drawBuckling,
};

function drawTorsion(svg) {
  const torque = Math.min(400, Math.max(20, readNumber("#torque", 200)));
  const shear = torsionShearPa(torque) / 1e6;
  const twist = twistRad(torque);
  svg.append(el("circle", { cx: 220, cy: 140, r: 70, fill: "none", stroke: INK, "stroke-width": 8 }));
  svg.append(el("circle", { cx: 220, cy: 140, r: 3, fill: CYAN }));
  line(svg, 220, 140, 290, 140, SAND, 2);
  text(svg, 320, 80, `T = ${formatNumber(torque, 0)} N m`, INK, 16);
  text(svg, 320, 120, `tau = ${formatNumber(shear, 2)} MPa`, CYAN, 16);
  text(svg, 320, 160, `theta = ${formatNumber(twist, 4)} rad`, SAND, 16);
  text(svg, 40, 250, "Circular shaft, 40 mm diameter, 1 m long. Surface stress. G = E / (2(1+0.30)).", GREY, 13);
  say(`Torque ${formatNumber(torque, 0)} N m. Surface shear stress ${formatNumber(shear, 2)} MPa from T r / J. Twist ${formatNumber(twist, 4)} rad from T L / (G J). The centre is unstressed in torsion. This is not the beam's 1.2 MPa transverse shear.`);
}

function drawBuckling(svg) {
  const length = Math.min(4, Math.max(1, readNumber("#length", 2)));
  const pinned = eulerLoadN(length) / 1000;
  const free = eulerLoadN(length, 0.02, 200e9, 2) / 1000;
  const ratio = slendernessRatio(length);
  line(svg, 180, 40, 180, 240, INK, 4);
  line(svg, 150, 40, 210, 40, CYAN, 2);
  line(svg, 150, 240, 210, 240, CYAN, 2);
  text(svg, 240, 80, `L = ${formatNumber(length, 2)} m`, INK, 16);
  text(svg, 240, 120, `Pcr pin-pin ${formatNumber(pinned, 3)} kN`, CYAN, 16);
  text(svg, 240, 160, `Pcr fixed-free ${formatNumber(free, 3)} kN`, SAND, 16);
  text(svg, 240, 200, `KL/r = ${formatNumber(ratio, 1)}`, GREY, 16);
  say(`Ideal Euler load for a 20 mm circular column. Pin-pin K = 1 gives ${formatNumber(pinned, 3)} kN. Fixed-free K = 2 gives ${formatNumber(free, 3)} kN, one quarter of the pinned load at the same length. Slenderness ${formatNumber(ratio, 1)}. This is not a design load. Doubling the length divides the load by four.`);
}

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

if (typeof document !== "undefined") mountLaboratory(document);
