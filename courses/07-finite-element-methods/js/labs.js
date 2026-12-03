/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 07. These functions are JavaScript.
   They do not run Python. A bar drawn here is not a building. */

import {
  barShape,
  classroomBeam,
  exactUdlDownM,
  formatNumber,
  oneElementBeam,
  snapshot,
  twoBar,
  udlModel,
  wrongSupport,
} from "./fem.js";

const NS = "http://www.w3.org/2000/svg";
const INK = "#ecebe8";
const CYAN = "#22d3ee";
const SAND = "#c6b59a";
const GREY = "#9aa3ab";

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

function drawBar(svg, nodes) {
  const y = 150;
  const left = 80;
  const right = 560;
  line(svg, left, y, right, y, INK, 4);
  nodes.forEach((label, index) => {
    const x = left + (index * (right - left)) / (nodes.length - 1);
    svg.append(el("circle", { cx: x, cy: y, r: 7, fill: index === 0 ? SAND : CYAN }));
    text(svg, x - 28, y + 36, label, INK, 13);
  });
}

const drawers = {
  idealisation(svg) {
    drawBar(svg, ["node 0, fixed", "node 1", "node 2, 40 kN"]);
    text(svg, 70, 48, "A continuous bar, drawn as two elements", CYAN, 16);
    text(svg, 70, 78, "The line between nodes is the element, not the stress plot", GREY, 13);
    const values = snapshot();
    say(`Nodes ${values.bar_nodes}. Extension ${formatNumber(values.bar_extension_m * 1000, 1)} mm. The picture is the mesh. The extension is the analysis of this bar.`);
  },
  shape(svg) {
    const left = 80;
    const right = 560;
    const base = 200;
    line(svg, left, base, right, base, GREY, 1);
    let previous = null;
    for (let step = 0; step <= 20; step += 1) {
      const xi = -1 + step / 10;
      const [n1, n2] = barShape(xi);
      const x = left + ((xi + 1) / 2) * (right - left);
      const y1 = base - n1 * 120;
      const y2 = base - n2 * 120;
      if (previous) {
        line(svg, previous.x, previous.y1, x, y1, CYAN, 2);
        line(svg, previous.x, previous.y2, x, y2, INK, 2);
      }
      previous = { x, y1, y2 };
    }
    text(svg, 70, 40, "N1 falls from 1 to 0. N2 rises from 0 to 1.", CYAN, 16);
    text(svg, 70, 68, "At xi = 0 each shape function is 1/2, and the sum is 1.", INK, 14);
    say("Linear interpolation. Partition of unity holds. This is not yet a stiffness.");
  },
  assembly(svg) {
    drawBar(svg, ["u0 = 0", "u1 = 0.4 mm", "u2 = 0.8 mm"]);
    const bar = twoBar();
    text(svg, 70, 48, "Two element stiffnesses share the middle node", CYAN, 16);
    say(`k = ${formatNumber(bar.kNPerM, 4)} N/m on each 1 m element. u = [${bar.u.map((value) => formatNumber(value, 4)).join(", ")}] m. Residual ${formatNumber(bar.residualN, 4)} N.`);
  },
  boundary(svg) {
    drawBar(svg, ["reaction", "free", "40 kN"]);
    const values = snapshot();
    text(svg, 70, 48, "The fixed node is removed from the unknown list", CYAN, 16);
    say(`Support force on node 0 is ${formatNumber(values.bar_reaction_n, 4)} N. It balances the 40000 N pull. The sign is the force on the bar.`);
  },
  quadrature(svg) {
    const values = snapshot();
    text(svg, 70, 80, "One Gauss point integrates the bar stiffness exactly.", CYAN, 16);
    text(svg, 70, 120, `The same one point misses the integral of xi squared by ${formatNumber(values.quadratic_one_point_error, 4)}.`, INK, 14);
    text(svg, 70, 160, "Two points integrate that quadratic. Exactness belongs to the polynomial degree.", GREY, 14);
    say(`Bar stiffness gap ${formatNumber(values.gauss_bar_gap_n_per_m, 4)} N/m. Quadratic one-point error ${formatNumber(values.quadratic_one_point_error, 4)}. Two-point error ${formatNumber(values.quadratic_two_point_error, 4)}.`);
  },
  recovery(svg) {
    drawBar(svg, ["strain 0.0004", "80 MPa", "80 MPa"]);
    const values = snapshot();
    text(svg, 70, 48, "Constant strain in each linear bar element", CYAN, 16);
    say(`Stress ${formatNumber(values.bar_stress_pa, 4)} Pa. Strain ${formatNumber(values.bar_strain, 4)}. Doubling E gives extension ${formatNumber(values.doubled_e_extension_m * 1000, 1)} mm.`);
  },
  beam(svg) {
    line(svg, 80, 160, 560, 190, INK, 3);
    text(svg, 70, 48, "Node under the 12 kN load. Two cubic elements.", CYAN, 16);
    text(svg, 200, 150, "12 kN", SAND, 14);
    const beam = classroomBeam();
    say(`Left ${formatNumber(beam.leftN, 4)} N. Right ${formatNumber(beam.rightN, 4)} N. Moment ${formatNumber(beam.momentNm, 4)} N m. Downward ${formatNumber(beam.downM * 1000, 4)} mm. Stress ${formatNumber(beam.stressPa, 4)} Pa.`);
  },
  loads(svg) {
    const single = oneElementBeam();
    const beam = classroomBeam();
    text(svg, 70, 70, "One element keeps the end reactions.", CYAN, 16);
    text(svg, 70, 110, "It does not keep the moment under the load.", INK, 16);
    say(`One element: downward ${formatNumber(single.downM * 1000, 4)} mm, moment ${formatNumber(single.momentNm, 4)} N m, left reaction ${formatNumber(single.leftN, 4)} N. Two elements: ${formatNumber(beam.downM * 1000, 4)} mm and ${formatNumber(beam.momentNm, 4)} N m.`);
  },
  refinement(svg) {
    const count = Number(document.querySelector("#elements")?.value || "2");
    const place = 1.5;
    const model = udlModel(count, place);
    const exact = exactUdlDownM(place);
    text(svg, 70, 70, `${count} equal elements. Sample at 1.5 m.`, CYAN, 16);
    text(svg, 70, 110, "A uniform load makes a quartic deflection.", INK, 14);
    text(svg, 70, 140, "Nodal values of this beam element can be exact while a sample between nodes is not.", GREY, 14);
    say(`Downward at 1.5 m: model ${formatNumber(model.downM * 1000, 4)} mm, exact ${formatNumber(exact * 1000, 4)} mm. Difference ${formatNumber((model.downM - exact) * 1000, 4)} mm.`);
  },
  wrong(svg) {
    const wrong = wrongSupport();
    line(svg, 80, 170, 560, 170, GREY, 3);
    svg.append(el("circle", { cx: 80, cy: 170, r: 7, fill: SAND }));
    svg.append(el("circle", { cx: 240, cy: 170, r: 7, fill: SAND }));
    svg.append(el("circle", { cx: 560, cy: 170, r: 7, fill: CYAN }));
    text(svg, 60, 210, "pin", SAND, 13);
    text(svg, 210, 210, "pin under the load", SAND, 13);
    text(svg, 500, 210, "free end", CYAN, 13);
    text(svg, 70, 48, "The support moved. The beam does not bend.", CYAN, 16);
    say(`Tip displacement ${formatNumber(wrong.downM, 4)} m. Left reaction ${formatNumber(wrong.leftN, 4)} N. Reaction at the loaded node ${formatNumber(wrong.loadNodeN, 4)} N. Equilibrium of this other structure holds.`);
  },
};

function paint() {
  const svg = root();
  const name = document.body.dataset.lab;
  const draw = drawers[name];
  if (!draw) throw new Error("This laboratory has no drawing.");
  draw(svg);
}

document.querySelector("#elements")?.addEventListener("change", paint);
paint();
