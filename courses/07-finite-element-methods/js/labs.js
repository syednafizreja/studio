/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 07. These functions are JavaScript.
   They do not run Python. A picture here is a teaching model, not a building. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  BAR_A_M2,
  BAR_L_M,
  BAR_N_N,
  BAR_Q_N_PER_M,
  DEPTH_M,
  E_PA,
  STRIP_HEIGHT_M,
  TRUSS_HEIGHT_M,
  TRUSS_SPAN_M,
  assembleBar,
  barShape,
  barStiffness,
  beamPoints,
  cantilever,
  classroomBeam,
  cstTip,
  exactUdlDown,
  formatNumber,
  gaussLegendre,
  patchStress,
  planeStrain,
  planeStress,
  quadraticShape,
  rectangleMesh,
  solveLinear,
  trussModel,
  udlAt,
  udlFieldReport,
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

function text(svg, x, y, value, fill = INK, size = 13) {
  const node = el("text", { x, y, fill, "font-size": size, "font-family": "Geist, ui-monospace, sans-serif" });
  node.textContent = value;
  svg.append(node);
}

function line(svg, x1, y1, x2, y2, stroke = INK, width = 2) {
  svg.append(el("line", { x1, y1, x2, y2, stroke, "stroke-width": width }));
}

function poly(svg, points, stroke, width = 2) {
  svg.append(el("polyline", {
    points: points.map((point) => point.join(",")).join(" "),
    fill: "none",
    stroke,
    "stroke-width": width,
  }));
}

function say(value) {
  const node = document.querySelector("#readout");
  if (node) node.textContent = value;
}

function read(id, fallback) {
  const node = document.querySelector(`#${id}`);
  if (!node) return fallback;
  if (node.type === "checkbox") return node.checked;
  const value = Number(node.value);
  return Number.isFinite(value) ? value : fallback;
}

function tipForce() {
  return Math.min(80000, Math.max(0, read("force", BAR_N_N)));
}

function root() {
  const svg = document.querySelector("#plot");
  if (!svg) throw new Error("This laboratory has no picture.");
  clear(svg);
  return svg;
}

function paintDiscrete(svg) {
  const count = read("elements", 2);
  const force = tipForce();
  const solved = assembleBar(count, 0, force);
  const scale = 180000;
  const left = 48;
  const width = 560;
  const base = 150;
  const analytical = [];
  for (let step = 0; step <= 40; step += 1) {
    const x = BAR_L_M * step / 40;
    analytical.push([left + width * x / BAR_L_M, base - (force * x / (E_PA * BAR_A_M2)) * scale]);
  }
  poly(svg, analytical, GREY, 2);
  const nodes = [];
  for (let index = 0; index <= count; index += 1) {
    const x = BAR_L_M * index / count;
    nodes.push([left + width * x / BAR_L_M, base - solved.displacement[index] * scale]);
  }
  poly(svg, nodes, CYAN, 3);
  nodes.forEach((point, index) => {
    svg.append(el("circle", { cx: point[0], cy: point[1], r: 5, fill: CYAN }));
    text(svg, point[0] - 8, point[1] + 22, String(index), INK, 12);
  });
  text(svg, 48, 36, "Grey: u = P x / (E A). Cyan: the nodal solution.", INK, 14);
  text(svg, 48, 250, `tip ${formatNumber(solved.displacement[count], 6)} m`, INK, 14);
  say([
    `elements ${count}`,
    `length of one element ${formatNumber(BAR_L_M / count, 4)} m`,
    `force ${formatNumber(force, 0)} N`,
    `analytical tip ${formatNumber(force * BAR_L_M / (E_PA * BAR_A_M2), 6)} m`,
    `discrete tip ${formatNumber(solved.displacement[count], 6)} m`,
    "At 40000 N the tip is 0.0008 m and the stress is 80 MPa. On this end load the straight elements reproduce the line.",
  ].join("\n"));
}

function paintShape(svg) {
  const u1 = read("u1", 0) / 1000;
  const u2 = read("u2", 0.8) / 1000;
  const station = read("station", 1);
  const shapes = barShape(station, BAR_L_M);
  const field = shapes[0] * u1 + shapes[1] * u2;
  const left = 48;
  const width = 560;
  const base = 200;
  const scale = 160000;
  poly(svg, [[left, base - u1 * scale], [left + width, base - u2 * scale]], CYAN, 3);
  const x = left + width * station / BAR_L_M;
  const y = base - field * scale;
  line(svg, x, base, x, y, SAND, 2);
  svg.append(el("circle", { cx: x, cy: y, r: 5, fill: SAND }));
  svg.append(el("circle", { cx: left, cy: base - u1 * scale, r: 5, fill: CYAN }));
  svg.append(el("circle", { cx: left + width, cy: base - u2 * scale, r: 5, fill: CYAN }));
  text(svg, 48, 32, "The line is N1 u1 + N2 u2.", INK, 14);
  const quadratic = quadraticShape(station, BAR_L_M);
  say([
    `N1 = 1 - x/L = ${formatNumber(shapes[0], 4)}`,
    `N2 = x/L = ${formatNumber(shapes[1], 4)}`,
    `sum ${formatNumber(shapes[0] + shapes[1], 4)}`,
    `u(x) = ${formatNumber(field, 6)} m`,
    `quadratic weights at the same x sum to ${formatNumber(quadratic.reduce((sum, value) => sum + value, 0), 4)}`,
    "A shared nodal value is what makes two neighbouring elements meet.",
  ].join("\n"));
}

function paintStiffness(svg) {
  const length = read("length", 1);
  const stiffness = barStiffness(length);
  const strain = [-1 / length, 1 / length];
  text(svg, 40, 40, `B = [${formatNumber(strain[0], 4)}, ${formatNumber(strain[1], 4)}]  1/m`, INK, 16);
  text(svg, 40, 80, `EA/L = ${formatNumber(stiffness[0][0], 4)} N/m`, INK, 16);
  text(svg, 40, 120, `ke = [[${formatNumber(stiffness[0][0], 4)}, ${formatNumber(stiffness[0][1], 4)}],`, INK, 16);
  text(svg, 40, 148, `      [${formatNumber(stiffness[1][0], 4)}, ${formatNumber(stiffness[1][1], 4)}]] N/m`, INK, 16);
  const force = tipForce();
  const tip = force * length / (E_PA * BAR_A_M2);
  text(svg, 40, 200, `one element, fixed at 0, ${formatNumber(force, 0)} N at L: u(L) = ${formatNumber(tip, 6)} m`, INK, 15);
  text(svg, 40, 236, "Course 05 writes the same end movement as P L / (E A).", INK, 14);
  say([
    `force ${formatNumber(force, 0)} N`,
    `L ${formatNumber(length, 4)} m`,
    `E ${formatNumber(E_PA, 4)} Pa`,
    `A ${formatNumber(BAR_A_M2, 6)} m^2`,
    `integrand B^T E A B is constant, so the integral is that matrix times L`,
    `consistent uniform load on this length would be ${formatNumber(BAR_Q_N_PER_M * length / 2, 4)} N at each node`,
  ].join("\n"));
}

function paintAssembly(svg) {
  const count = read("count", 2);
  const force = tipForce();
  const length = BAR_L_M / count;
  const local = barStiffness(length);
  const size = count + 1;
  const matrix = Array.from({ length: size }, () => Array(size).fill(0));
  const from = Array.from({ length: size }, () => Array(size).fill(""));
  for (let element = 0; element < count; element += 1) {
    for (let row = 0; row < 2; row += 1) {
      for (let column = 0; column < 2; column += 1) {
        matrix[element + row][element + column] += local[row][column];
        from[element + row][element + column] += `e${element} `;
      }
    }
  }
  const solved = assembleBar(count, 0, force);
  text(svg, 24, 28, `Each entry is the sum of the element stiffnesses that touch it. k = ${formatNumber(local[0][0], 4)} N/m`, INK, 14);
  for (let row = 0; row < size; row += 1) {
    for (let column = 0; column < size; column += 1) {
      const x = 36 + column * 110;
      const y = 70 + row * 48;
      text(svg, x, y, formatNumber(matrix[row][column], 3), matrix[row][column] ? CYAN : GREY, 13);
      text(svg, x, y + 16, from[row][column].trim() || "0", SAND, 11);
    }
  }
  say([
    solved.displacement.map((value, index) => `u${index} ${formatNumber(value, 6)} m`).join("\n"),
    `tip force ${formatNumber(force, 0)} N`,
    `support force on the bar at node 0: ${formatNumber(solved.reaction[0], 4)} N`,
    "At 40000 N and 2 m the tip displacement is 0.0008 m.",
    "A sand tag names the element that wrote that term.",
  ].join("\n"));
}

function paintBoundary(svg) {
  const fixed = read("fixed", true);
  const force = tipForce();
  const stiffness = barStiffness(BAR_L_M);
  text(svg, 36, 40, "Full element, both axial degrees of freedom.", INK, 15);
  text(svg, 36, 72, `K = [[${formatNumber(stiffness[0][0], 4)}, ${formatNumber(stiffness[0][1], 4)}], [${formatNumber(stiffness[1][0], 4)}, ${formatNumber(stiffness[1][1], 4)}]] N/m`, INK, 14);
  if (!fixed) {
    try {
      solveLinear(stiffness, [0, force]);
      text(svg, 36, 120, "The solver returned a displacement.", SAND, 16);
      say("The free bar should have been rejected.");
    } catch (error) {
      text(svg, 36, 130, "The reduced system was not formed.", INK, 16);
      text(svg, 36, 170, "No spring was added.", CYAN, 16);
      say(String(error.message));
    }
    return;
  }
  const free = solveLinear([[stiffness[1][1]]], [force - stiffness[1][0] * 0]);
  const reaction = stiffness[0][0] * 0 + stiffness[0][1] * free[0] - 0;
  text(svg, 36, 120, "Kff uf = Ff - Kfc uc, with uc = 0.", INK, 16);
  text(svg, 36, 160, `uf = ${formatNumber(free[0], 6)} m`, CYAN, 16);
  text(svg, 36, 196, `reaction on the bar = ${formatNumber(reaction, 4)} N`, INK, 16);
  say([
    `Kff ${formatNumber(stiffness[1][1], 4)} N/m`,
    `Ff ${formatNumber(force, 0)} N`,
    "At 40000 N the free displacement is 0.0008 m and the reaction on the bar is -40000 N.",
    `Kfc uc = 0 because the prescribed displacement is zero`,
    "The reaction is a row of K u minus the applied force. It is not a second load.",
  ].join("\n"));
}

function paintTruss(svg) {
  const load = read("load", 12000);
  const model = trussModel(load);
  const nodes = [[0, 0], [TRUSS_SPAN_M, 0], [TRUSS_SPAN_M / 2, TRUSS_HEIGHT_M]];
  const map = ([x, y]) => [80 + x * 80, 250 - y * 40];
  const drawn = nodes.map(map);
  [[0, 2], [1, 2], [0, 1]].forEach(([i, j], index) => {
    line(svg, drawn[i][0], drawn[i][1], drawn[j][0], drawn[j][1], CYAN, 3);
    const midX = (drawn[i][0] + drawn[j][0]) / 2;
    const midY = (drawn[i][1] + drawn[j][1]) / 2;
    text(svg, midX + 6, midY - 6, `${formatNumber(model.forcesN[index], 1)} N`, INK, 13);
  });
  drawn.forEach((point, index) => {
    svg.append(el("circle", { cx: point[0], cy: point[1], r: 5, fill: CYAN }));
    text(svg, point[0] - 8, point[1] + 18, "ABC"[index], INK, 13);
  });
  text(svg, 36, 28, `Apex load ${formatNumber(load, 1)} N downward. Tension is positive.`, INK, 14);
  say([
    `left rafter ${formatNumber(model.forcesN[0], 4)} N`,
    `right rafter ${formatNumber(model.forcesN[1], 4)} N`,
    `chord ${formatNumber(model.forcesN[2], 4)} N`,
    `Ay ${formatNumber(model.ayN, 4)} N`,
    `By ${formatNumber(model.byN, 4)} N`,
    `apex downward ${formatNumber(model.apexDownM, 6)} m`,
    "There is no rotational stiffness. The joints are pins.",
  ].join("\n"));
}

function paintBeam(svg) {
  const kind = document.querySelector("#kind")?.value || "cantilever";
  const elements = read("elements", 2);
  const points = beamPoints(kind, elements);
  const xs = points.map((point) => point[0]);
  const vs = points.map((point) => point[1]);
  const minV = Math.min(...vs, 0);
  const maxV = Math.max(...vs, 0);
  const span = Math.max(...xs);
  const left = 48;
  const width = 560;
  const top = 40;
  const height = 180;
  const yOf = (value) => top + height * (maxV - value) / Math.max(maxV - minV, 1e-9);
  poly(svg, points.map(([x, value]) => [left + width * x / span, yOf(value)]), CYAN, 3);
  line(svg, left, yOf(0), left + width, yOf(0), GREY, 1);
  text(svg, 48, 250, "v is positive upward. A downward load is negative.", INK, 14);
  const lines = [`kind ${kind}`];
  if (kind === "cantilever") {
    const tip = cantilever();
    lines.push(`downward tip ${formatNumber(tip.downM, 6)} m`);
    lines.push(`rotation magnitude ${formatNumber(tip.rotationRad, 6)} rad`);
    lines.push(`upward reaction ${formatNumber(tip.reactionN, 4)} N`);
  } else if (kind === "classroom") {
    const beam = classroomBeam();
    lines.push(`downward at 2 m ${formatNumber(beam.downM, 6)} m`);
    lines.push(`left reaction ${formatNumber(beam.leftN, 4)} N`);
    lines.push(`right reaction ${formatNumber(beam.rightN, 4)} N`);
    lines.push(`sagging moment ${formatNumber(beam.momentNm, 4)} N m`);
  } else if (kind === "wrong") {
    const wrong = wrongSupport();
    lines.push(`tip downward ${formatNumber(wrong.tipDownM, 6)} m`);
    lines.push(`left reaction ${formatNumber(wrong.leftN, 4)} N`);
    lines.push(`reaction at the loaded node ${formatNumber(wrong.loadNodeN, 4)} N`);
  } else {
    const field = udlFieldReport(elements);
    lines.push(`elements ${elements}`);
    lines.push(`downward at 1.5 m ${formatNumber(udlAt(elements, 1.5), 6)} m`);
    lines.push(`closed form at 1.5 m ${formatNumber(exactUdlDown(1.5), 6)} m`);
    lines.push(`relative L2 of the whole curve ${formatNumber(field.relativeL2, 6)}`);
    lines.push("A station can match because it is a node. The L2 number uses the curve between nodes.");
  }
  say(lines.join("\n"));
}

function paintQuadrature(svg) {
  const count = read("points", 1);
  const rule = gaussLegendre(count);
  let integral = 0;
  rule.forEach(([place, weight], index) => {
    const contribution = weight * place * place;
    integral += contribution;
    text(svg, 36, 48 + index * 36, `point ${formatNumber(place, 6)}, weight ${formatNumber(weight, 4)}, weight * xi^2 = ${formatNumber(contribution, 6)}`, INK, 15);
  });
  const exact = 2 / 3;
  text(svg, 36, 180, `sum ${formatNumber(integral, 6)}`, CYAN, 16);
  text(svg, 36, 214, `exact integral of xi^2 on [-1, 1] is ${formatNumber(exact, 6)}`, INK, 15);
  text(svg, 36, 248, `error ${formatNumber(exact - integral, 6)}`, SAND, 16);
  const length = 1;
  let stiffness = 0;
  const derivative = 1 / length;
  rule.forEach(([, weight]) => {
    stiffness += weight * E_PA * BAR_A_M2 * derivative * derivative * (length / 2);
  });
  say([
    `Gauss points ${count}`,
    `bar stiffness sample ke_11 ${formatNumber(stiffness, 4)} N/m`,
    `closed ke_11 for L = 1 m is ${formatNumber(barStiffness(1)[0][0], 4)} N/m`,
    "One point integrates a constant. It does not integrate xi squared.",
  ].join("\n"));
}

function paintConstitutive(svg) {
  const modulus = read("modulus", 200) * 1e9;
  const poisson = read("poisson", 0.3);
  const stress = planeStress(modulus, poisson);
  const strain = planeStrain(modulus, poisson);
  text(svg, 28, 32, "Plane stress D, pascals. This is in-plane elasticity, not plate bending.", INK, 14);
  stress.forEach((row, index) => {
    text(svg, 28, 72 + index * 28, row.map((value) => formatNumber(value, 4)).join("   "), CYAN, 14);
  });
  text(svg, 28, 180, "Plane strain D, shown after the stress matrix.", INK, 14);
  strain.forEach((row, index) => {
    text(svg, 28, 210 + index * 28, row.map((value) => formatNumber(value, 4)).join("   "), GREY, 13);
  });
  say([
    `E ${formatNumber(modulus, 4)} Pa`,
    `nu ${formatNumber(poisson, 4)}`,
    `plane-stress D11 ${formatNumber(stress[0][0], 6)} Pa`,
    `plane-strain D11 ${formatNumber(strain[0][0], 6)} Pa`,
    "Plane stress sets sigma_z to zero. Plane strain sets epsilon_z to zero.",
  ].join("\n"));
}

function paintCst(svg) {
  const columns = read("columns", 2);
  const length = 2;
  const rows = 2;
  const mesh = rectangleMesh(length, DEPTH_M, columns, rows);
  const width = 520;
  const height = 180;
  const left = 60;
  const top = 40;
  mesh.triangles.forEach((triangle) => {
    const points = triangle.map((index) => {
      const [x, y] = mesh.nodes[index];
      return [left + width * x / length, top + height * (1 - y / DEPTH_M)];
    });
    svg.append(el("polygon", {
      points: points.map((point) => point.join(",")).join(" "),
      fill: "none",
      stroke: CYAN,
      "stroke-width": 1.4,
    }));
  });
  const stress = patchStress();
  const tip = cstTip(columns, rows);
  text(svg, 28, 28, `Rectangle ${formatNumber(length, 0)} m by ${formatNumber(DEPTH_M, 2)} m, ${columns} by ${rows}. Tip downward ${formatNumber(tip, 6)} m.`, INK, 14);
  say([
    `triangles ${mesh.triangles.length}`,
    `nodes ${mesh.nodes.length}`,
    `patch sigma_x ${formatNumber(stress[0], 4)} Pa`,
    `patch sigma_y ${formatNumber(stress[1], 6)} Pa`,
    `patch tau ${formatNumber(stress[2], 6)} Pa`,
    `cantilever tip on this mesh ${formatNumber(tip, 6)} m`,
    "The patch is a different rectangle, a thin strip with the bar area. The picture is the bending mesh.",
  ].join("\n"));
}

function paintMesh(svg) {
  const columns = read("columns", 2);
  const rows = read("rows", 1);
  const length = BAR_L_M;
  const mesh = rectangleMesh(length, STRIP_HEIGHT_M, columns, rows);
  const left = 70;
  const top = 70;
  const width = 500;
  const height = 140;
  mesh.triangles.forEach((triangle, element) => {
    const points = triangle.map((index) => {
      const [x, y] = mesh.nodes[index];
      return [left + width * x / length, top + height * (1 - y / STRIP_HEIGHT_M)];
    });
    svg.append(el("polygon", {
      points: points.map((point) => point.join(",")).join(" "),
      fill: "none",
      stroke: CYAN,
      "stroke-width": 1.5,
    }));
    const midX = points.reduce((sum, point) => sum + point[0], 0) / 3;
    const midY = points.reduce((sum, point) => sum + point[1], 0) / 3;
    text(svg, midX - 6, midY, `e${element}`, SAND, 12);
  });
  mesh.nodes.forEach(([x, y], index) => {
    const px = left + width * x / length;
    const py = top + height * (1 - y / STRIP_HEIGHT_M);
    svg.append(el("circle", { cx: px, cy: py, r: 4, fill: CYAN }));
    text(svg, px + 6, py - 6, String(index), INK, 12);
  });
  text(svg, 28, 28, "Structured node id = row * (columns + 1) + column. Gmsh is not called here.", INK, 14);
  say([
    `nodes ${mesh.nodes.length}`,
    `triangles ${mesh.triangles.length}`,
    "This count is the structured mesh. It is not a Gmsh count.",
    "If Gmsh is missing, the Python exercise says so and invents nothing.",
  ].join("\n"));
}

function paintConvergence(svg) {
  const station = read("station", 1.5);
  const exact = exactUdlDown(station);
  const rows = [1, 2, 4].map((count) => ({ count, value: udlAt(count, station), field: udlFieldReport(count).relativeL2 }));
  const tips = [2, 4, 8].map((count) => ({ count, value: cstTip(count, 2) }));
  const beam = cantilever().downM;
  text(svg, 28, 32, `UDL beam at ${formatNumber(station, 1)} m, downward metres`, INK, 14);
  rows.forEach((row, index) => {
    const bar = 280 * row.value / exact;
    line(svg, 180, 58 + index * 28, 180 + bar, 58 + index * 28, CYAN, 10);
    text(svg, 28, 62 + index * 28, `${row.count} el`, INK, 13);
    text(svg, 470, 62 + index * 28, formatNumber(row.value, 6), INK, 13);
  });
  text(svg, 28, 160, `closed form ${formatNumber(exact, 6)} m`, INK, 14);
  text(svg, 28, 196, "Plane-stress CST cantilever tip, compared with the beam formula", INK, 14);
  tips.forEach((row, index) => {
    text(svg, 28, 226 + index * 22, `${row.count} columns: ${formatNumber(row.value, 6)} m`, CYAN, 14);
  });
  say([
    `station ${formatNumber(station, 1)} m`,
    `closed form ${formatNumber(exact, 6)} m`,
    ...rows.map((row) => `${row.count} elements at the station ${formatNumber(row.value, 6)} m, relative L2 ${formatNumber(row.field, 6)}`),
    "The station row is not the field error. Relative L2 integrates the curve.",
    `Euler-Bernoulli cantilever ${formatNumber(beam, 6)} m`,
    `finest CST tip ${formatNumber(tips[2].value, 6)} m`,
    "The CST values rise as the mesh is refined.",
    "They stay far from the beam formula. That gap is the model, not only the mesh.",
    "A smooth picture of either field would not decide which model was posed.",
  ].join("\n"));
}

const PAINT = {
  discrete: paintDiscrete,
  shape: paintShape,
  stiffness: paintStiffness,
  assembly: paintAssembly,
  boundary: paintBoundary,
  truss: paintTruss,
  beam: paintBeam,
  quadrature: paintQuadrature,
  constitutive: paintConstitutive,
  cst: paintCst,
  mesh: paintMesh,
  convergence: paintConvergence,
};

function paint() {
  const name = document.body.dataset.lab;
  const draw = PAINT[name];
  if (!draw) return;
  draw(root());
}

document.querySelectorAll("input, select").forEach((node) => {
  node.addEventListener("input", paint);
  node.addEventListener("change", paint);
});
paint();

if (typeof document !== "undefined") mountLaboratory(document);
