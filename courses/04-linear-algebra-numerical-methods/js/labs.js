/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 04. These functions are JavaScript.
   They do not run Python. A spring chain drawn here is not a building. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  END_LOAD_N,
  STIFFNESS_N_PER_M,
  assembleChain,
  classroomChain,
  classifySystem,
  choppedElimination,
  condition1,
  conjugateGradient,
  cooEntries,
  eliminationFrames,
  formatNumber,
  formatRows,
  gaussLegendre,
  gaussSeidel,
  gaussianSolve,
  gramSchmidt,
  jacobi,
  leastSquaresNormal,
  matmul,
  matvec,
  norm2,
  reduceFixedLeft,
  residual,
  simpson,
  springLocal,
  svdThin,
  symmetricEigenvalues,
  trapezoid,
  zeroPivotCase,
} from "./linalg.js";

const NS = "http://www.w3.org/2000/svg";
const W = 640;
const H = 280;
const INK = "#ecebe8";
const CYAN = "#22d3ee";
const GREY = "#9aa3ab";
const RULE = "#222225";

function el(name, attrs) {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
  return node;
}

function read(id) {
  const node = document.querySelector(id);
  const value = Number(node.value);
  if (!Number.isFinite(value)) throw new Error("A control is not a finite number.");
  return value;
}

function say(text) {
  const node = document.querySelector("#readout");
  if (node) node.textContent = text;
}

function clear(svg) {
  while (svg.firstChild) svg.removeChild(svg.firstChild);
}

function svgRoot() {
  const svg = document.querySelector("#plot");
  if (!svg) throw new Error("This laboratory has no picture.");
  clear(svg);
  return svg;
}

function text(svg, x, y, value, fill = INK, size = 14) {
  const node = el("text", { x, y, fill, "font-size": size, "font-family": "Geist, ui-monospace, sans-serif" });
  node.textContent = value;
  svg.append(node);
}

function cell(svg, x, y, w, h, value, fill) {
  svg.append(el("rect", { x, y, width: w, height: h, fill: "none", stroke: RULE }));
  text(svg, x + 8, y + h / 2 + 4, formatNumber(value, 3), fill, 13);
}

function drawMatrix(svg, matrix, originX, originY, highlight) {
  const w = 78;
  const h = 36;
  matrix.forEach((row, i) => {
    row.forEach((value, j) => {
      const hot = highlight && highlight[0] === i && highlight[1] === j;
      cell(svg, originX + j * w, originY + i * h, w, h, value, hot ? CYAN : INK);
    });
  });
}

function multiply() {
  const a = [
    [read("#a00"), read("#a01")],
    [read("#a10"), read("#a11")],
  ];
  const b = [
    [read("#b00"), read("#b01")],
    [read("#b10"), read("#b11")],
  ];
  const ab = matmul(a, b);
  const ba = matmul(b, a);
  const svg = svgRoot();
  text(svg, 24, 28, "A B", CYAN, 16);
  drawMatrix(svg, ab, 24, 44);
  text(svg, 340, 28, "B A", GREY, 16);
  drawMatrix(svg, ba, 340, 44);
  const same = ab.every((row, i) => row.every((value, j) => value === ba[i][j]));
  text(svg, 24, 250, same ? "These two products agree." : "These two products do not agree.", INK, 16);
  const term = `${formatNumber(a[0][0], 3)}*${formatNumber(b[0][0], 3)} + ${formatNumber(a[0][1], 3)}*${formatNumber(b[1][0], 3)} = ${formatNumber(ab[0][0], 4)}`;
  say(`Entry (1, 1) of A B is the first row of A dotted with the first column of B.\n${term}\n\nA B\n${formatRows(ab)}\n\nB A\n${formatRows(ba)}\n\nMatrix multiplication is a sum of products. It is not entrywise multiplication.`);
}

function springChain(members, stiffness) {
  const full = assembleChain(Array(members).fill(stiffness));
  const loads = Array(members + 1).fill(0);
  loads[loads.length - 1] = END_LOAD_N;
  const [reduced, reducedLoad] = reduceFixedLeft(full, loads);
  const free = gaussianSolve(reduced, reducedLoad);
  return { full, reduced, reducedLoad, displacements: [0].concat(free) };
}

function readStiffness() {
  const node = document.querySelector("#stiffness");
  if (!node) return STIFFNESS_N_PER_M;
  const value = Number(node.value);
  if (!Number.isFinite(value) || value <= 0) return STIFFNESS_N_PER_M;
  return value;
}

function elimination() {
  const members = Number(document.querySelector("#members").value);
  const stiffness = readStiffness();
  const chain = springChain(members, stiffness);
  const frames = eliminationFrames(chain.reduced, chain.reducedLoad, true);
  const solved = gaussianSolve(chain.reduced, chain.reducedLoad);
  const svg = svgRoot();
  const gap = 520 / (members + 1);
  for (let i = 0; i <= members; i += 1) {
    const x = 48 + i * gap;
    svg.append(el("circle", { cx: x, cy: 150, r: i === 0 ? 5 : 7, fill: i === 0 ? GREY : CYAN }));
    text(svg, x - 16, 190, formatNumber(chain.displacements[i], 3), INK, 13);
    if (i < members) svg.append(el("line", { x1: x, y1: 150, x2: x + gap, y2: 150, stroke: GREY, "stroke-width": 2 }));
  }
  text(svg, 24, 40, "Fixed node in grey. Free nodes in cyan. Numbers are metres.", GREY, 14);
  const lines = frames.map((frame) => `${frame.title}\n${formatRows(frame.rows, 4)}`).join("\n\n");
  say(`${lines}\n\nStiffness ${formatNumber(stiffness, 0)} N/m. End load ${formatNumber(END_LOAD_N, 0)} N.\nBack substitution gives [${solved.map((value) => formatNumber(value, 6)).join(", ")}] m.\nResidual norm ${formatNumber(norm2(residual(chain.reduced, solved, chain.reducedLoad)), 6)} N.\nAt 100 N/m and two springs the free displacements are 0.1 m and 0.2 m. A stiffer spring moves less.`);
}

function pivoting() {
  const digits = Math.min(6, Math.max(2, Number(document.querySelector("#digits")?.value ?? 3)));
  const [naive, pivoted] = choppedElimination(digits);
  const [failed, solved] = zeroPivotCase();
  const svg = svgRoot();
  text(svg, 24, 40, `${digits}-digit chopping`, CYAN, 16);
  text(svg, 24, 80, `No exchange: x = ${formatNumber(naive[0], 2)}, y = ${formatNumber(naive[1], 2)}`, INK, 16);
  text(svg, 24, 112, `Partial pivot: x = ${formatNumber(pivoted[0], 2)}, y = ${formatNumber(pivoted[1], 2)}`, INK, 16);
  text(svg, 24, 168, "Literal zero pivot", CYAN, 16);
  text(svg, 24, 208, failed ? "Naive elimination stopped." : "Naive elimination did not stop.", INK, 16);
  text(svg, 24, 240, `After a swap: x = ${formatNumber(solved[0], 2)}, y = ${formatNumber(solved[1], 2)}`, INK, 16);
  say(`Chopping keeps ${digits} digits. The system is\n1e-4 x + 1 y = 1\n1 x + 1 y = 2\nThe solution is near (1, 1).\nWithout an exchange: (${formatNumber(naive[0], 4)}, ${formatNumber(naive[1], 4)}).\nWith partial pivoting: (${formatNumber(pivoted[0], 4)}, ${formatNumber(pivoted[1], 4)}).\nThree digits is the lesson case: the first unknown is lost unless the rows are exchanged.\n\nA separate matrix [[0, 1], [1, 1]] has a zero on the diagonal. Naive elimination ${failed ? "stops" : "continues"}. After swapping the rows the solution is (${solved[0]}, ${solved[1]}).`);
}

function conditioning() {
  const delta = read("#delta");
  const spring = classroomChain(2);
  const mild = [
    [100, 100],
    [100, 101],
  ];
  const mildLoad = [200, 201 + delta];
  const springLoad = [spring.reducedLoad[0], spring.reducedLoad[1] + delta];
  const mildX = gaussianSolve(mild, mildLoad);
  const springX = gaussianSolve(spring.reduced, springLoad);
  const mildTrue = gaussianSolve(mild, [200, 201]);
  const svg = svgRoot();
  text(svg, 24, 36, "Change in the solution when the last load entry moves", GREY, 14);
  text(svg, 24, 90, `Spring chain, cond1 = ${formatNumber(condition1(spring.reduced), 3)}`, CYAN, 16);
  text(svg, 24, 118, `du = ${formatNumber(springX[0] - spring.displacements[1], 4)}, ${formatNumber(springX[1] - spring.displacements[2], 4)} m`, INK, 16);
  text(svg, 24, 170, `Ill-conditioned pair, cond1 = ${formatNumber(condition1(mild), 3)}`, CYAN, 16);
  text(svg, 24, 198, `du = ${formatNumber(mildX[0] - mildTrue[0], 4)}, ${formatNumber(mildX[1] - mildTrue[1], 4)}`, INK, 16);
  const guess = [0, 2];
  const eps = 1 / 1024;
  const awkward = [
    [1, 1],
    [1, 1 + eps],
  ];
  const awkwardLoad = [2, 2 + eps];
  say(`Delta added to the last load entry: ${formatNumber(delta, 4)}.\n\nSpring solution [m]: ${springX.map((value) => formatNumber(value, 6)).join(", ")}\nIll-conditioned solution: ${mildX.map((value) => formatNumber(value, 6)).join(", ")}\n\nA different lesson in the same page of arithmetic: the guess [0, 2] for\n[[1, 1], [1, 1+1/1024]] [x, y] = [2, 2+1/1024]\nhas residual norm ${formatNumber(norm2(residual(awkward, guess, awkwardLoad)), 6)}\nand solution error ${formatNumber(norm2([1, 1 - 2]), 4)}.\nA small residual is not a small error when the matrix is sensitive.`);
}

function leastSquares() {
  const y = [read("#y0"), read("#y1"), read("#y2")];
  const design = [
    [1, 0],
    [1, 1],
    [1, 2],
  ];
  const fit = leastSquaresNormal(design, y);
  const svg = svgRoot();
  const xs = [0, 1, 2];
  const ys = y.concat(xs.map((t) => fit[0] + fit[1] * t));
  const y0 = Math.min(...ys) - 0.5;
  const y1 = Math.max(...ys) + 0.5;
  const sx = (t) => 48 + (t / 2) * 520;
  const sy = (value) => H - 36 - ((value - y0) / (y1 - y0)) * 200;
  svg.append(el("line", { x1: 48, y1: sy(0), x2: 600, y2: sy(0), stroke: RULE }));
  svg.append(el("line", { x1: sx(0), y1: sy(y0), x2: sx(2), y2: sy(y1), stroke: "none" }));
  svg.append(el("line", { x1: sx(0), y1: sy(fit[0]), x2: sx(2), y2: sy(fit[0] + 2 * fit[1]), stroke: CYAN, "stroke-width": 2 }));
  const residuals = [];
  xs.forEach((t, i) => {
    const predicted = fit[0] + fit[1] * t;
    residuals.push(y[i] - predicted);
    svg.append(el("line", { x1: sx(t), y1: sy(y[i]), x2: sx(t), y2: sy(predicted), stroke: GREY }));
    svg.append(el("circle", { cx: sx(t), cy: sy(y[i]), r: 5, fill: INK }));
  });
  say(`Design matrix A has a column of ones and a column of t.\nObservations b = [${y.map((value) => formatNumber(value, 4)).join(", ")}]\nNormal equations A^T A x = A^T b.\nIntercept ${formatNumber(fit[0], 6)}, slope ${formatNumber(fit[1], 6)}.\nResiduals [${residuals.map((value) => formatNumber(value, 6)).join(", ")}].\nResidual norm ${formatNumber(norm2(residuals), 6)}.\nThe line is the orthogonal projection of b onto the column space of A. The points need not lie on it.`);
}

function qrLab() {
  const scale = Math.min(3, Math.max(0.2, Number(document.querySelector("#column")?.value ?? 1)));
  const design = [
    [1, 0],
    [1, scale],
    [1, 2 * scale],
  ];
  const { q, r } = gramSchmidt(design);
  const product = matmul(transposeSafe(q), q);
  const svg = svgRoot();
  text(svg, 24, 32, "Q, then R", CYAN, 16);
  drawMatrix(svg, q, 24, 52);
  drawMatrix(svg, r, 360, 52);
  text(svg, 24, 230, "Classical Gram-Schmidt on the three-point design matrix.", GREY, 14);
  say(`Second column scale ${formatNumber(scale, 2)}. At scale 1 the columns are [1, 1, 1] and [0, 1, 2].\nA = Q R for that design.\n\nQ\n${formatRows(q, 6)}\n\nR\n${formatRows(r, 6)}\n\nQ^T Q\n${formatRows(product, 6)}\n\nThe off-diagonal entries are roundoff, not a second basis vector. R[1,1] is the length of the first column, sqrt(3), and it does not change with this scale.`);
}

function transposeSafe(matrix) {
  return matrix[0].map((_, j) => matrix.map((row) => row[j]));
}

function svdLab() {
  const matrix = [
    [read("#s00"), read("#s01")],
    [read("#s10"), read("#s11")],
  ];
  let report;
  try {
    const { sigmas } = svdThin(matrix);
    const rank = sigmas.filter((value) => value > 1e-8).length;
    const svg = svgRoot();
    sigmas.forEach((value, i) => {
      const height = Math.min(180, value * 40);
      svg.append(el("rect", { x: 80 + i * 120, y: 220 - height, width: 48, height, fill: i === 0 ? CYAN : GREY }));
      text(svg, 70 + i * 120, 248, formatNumber(value, 4), INK, 14);
    });
    text(svg, 24, 36, `Rank counted from singular values above 1e-8: ${rank}`, INK, 16);
    report = `Singular values, largest first: ${sigmas.map((value) => formatNumber(value, 6)).join(", ")}.\nA numerically zero singular value means the columns are dependent at this tolerance.\nThe default matrix [[1, 1], [2, 2]] has rank 1 and second singular value 0.\nChanging one entry lifts that value. Rank here is a numerical count, not a proof about a structure.`;
  } catch (error) {
    report = error.message;
  }
  say(report);
}

function eigenLab() {
  const matrix = [
    [read("#ea"), read("#eb")],
    [read("#eb"), read("#ec")],
  ];
  const values = symmetricEigenvalues(matrix);
  const svg = svgRoot();
  const origin = [220, 150];
  svg.append(el("line", { x1: 40, y1: origin[1], x2: 420, y2: origin[1], stroke: RULE }));
  svg.append(el("line", { x1: origin[0], y1: 30, x2: origin[0], y2: 250, stroke: RULE }));
  values.forEach((value, index) => {
    const raw = [matrix[0][1], value - matrix[0][0]];
    const length = Math.hypot(raw[0], raw[1]) || 1;
    const dir = raw.map((entry) => entry / length);
    const colour = index === 0 ? CYAN : GREY;
    svg.append(el("line", {
      x1: origin[0],
      y1: origin[1],
      x2: origin[0] + dir[0] * 90,
      y2: origin[1] - dir[1] * 90,
      stroke: colour,
      "stroke-width": 2,
    }));
  });
  text(svg, 440, 80, `lambda1 ${formatNumber(values[0], 4)}`, CYAN, 14);
  text(svg, 440, 110, `lambda2 ${formatNumber(values[1], 4)}`, GREY, 14);
  const vector = [1, 1];
  const image = matvec(matrix, vector);
  say(`A = [[${formatNumber(matrix[0][0], 3)}, ${formatNumber(matrix[0][1], 3)}], [${formatNumber(matrix[1][0], 3)}, ${formatNumber(matrix[1][1], 3)}]]\nEigenvalues ${values.map((value) => formatNumber(value, 6)).join(", ")}.\nFor a symmetric 2 by 2 matrix the eigenvectors drawn here are orthogonal when both exist.\nA v for v = [1, 1] is [${image.map((value) => formatNumber(value, 4)).join(", ")}].\nIt is a multiple of v only when v is an eigenvector.`);
}

function modalLab() {
  const stiffness = read("#mk");
  const matrix = [
    [2 * stiffness, -stiffness],
    [-stiffness, stiffness],
  ];
  const values = symmetricEigenvalues(matrix);
  const svg = svgRoot();
  values.forEach((value, mode) => {
    const raw = [-stiffness, value - 2 * stiffness];
    const scale = 40 / (Math.max(Math.abs(raw[0]), Math.abs(raw[1])) || 1);
    const y = 70 + mode * 100;
    text(svg, 24, y - 24, `Mode ${mode + 1}, omega = ${formatNumber(Math.sqrt(value), 4)} rad/s`, mode === 0 ? CYAN : GREY, 14);
    [0, 1].forEach((node) => {
      const x = 180 + node * 160 + raw[node] * scale;
      svg.append(el("line", { x1: 180 + node * 160, y1: y, x2: x, y2: y, stroke: GREY }));
      svg.append(el("circle", { cx: x, cy: y, r: 8, fill: mode === 0 ? CYAN : INK }));
    });
  });
  say(`Mass matrix M = I, in kilograms. Stiffness is ${formatNumber(stiffness, 2)} N/m on each of two springs.\nK phi = omega^2 M phi.\nomega^2 = ${values.map((value) => formatNumber(value, 6)).join(", ")}.\nThis is a two-mass teaching model. It is not a building mode and not a diaphragm mode.`);
}

function assemblyLab() {
  const members = Number(document.querySelector("#members").value);
  const stiffness = readStiffness();
  const full = assembleChain(Array(members).fill(stiffness));
  const chain = springChain(members, stiffness);
  const triples = cooEntries(chain.reduced);
  const svg = svgRoot();
  text(svg, 24, 28, "Reduced stiffness, N/m", CYAN, 14);
  drawMatrix(svg, chain.reduced, 24, 44, [0, 0]);
  const local = springLocal(stiffness);
  text(svg, 360, 28, "One local spring", GREY, 14);
  drawMatrix(svg, local, 360, 44);
  say(`Stiffness ${formatNumber(stiffness, 0)} N/m.\nFull matrix, including the fixed node\n${formatRows(full, 2)}\n\nAfter deleting degree of freedom 0\n${formatRows(chain.reduced, 2)}\n\nNonzeros in the reduced matrix: ${triples.length}. Dense entries: ${chain.reduced.length ** 2}.\nEach local [[k, -k], [-k, k]] is added into the two node numbers it joins.\nDisplacements [m]: ${chain.displacements.map((value) => formatNumber(value, 4)).join(", ")}.\nAt 100 N/m and two springs those free displacements are 0.1 m and 0.2 m.`);
}

function history(kind, matrix, rhs) {
  const n = rhs.length;
  const x = Array(n).fill(0);
  const errors = [];
  for (let step = 0; step < 40; step += 1) {
    if (kind === "jacobi") {
      const updated = Array(n).fill(0);
      for (let i = 0; i < n; i += 1) {
        let total = rhs[i];
        for (let j = 0; j < n; j += 1) if (j !== i) total -= matrix[i][j] * x[j];
        updated[i] = total / matrix[i][i];
      }
      for (let i = 0; i < n; i += 1) x[i] = updated[i];
    } else {
      for (let i = 0; i < n; i += 1) {
        let total = rhs[i];
        for (let j = 0; j < n; j += 1) if (j !== i) total -= matrix[i][j] * x[j];
        x[i] = total / matrix[i][i];
      }
    }
    errors.push(norm2(residual(matrix, x, rhs)));
  }
  return errors;
}

function iterativeLab() {
  const stiffness = readStiffness();
  const chain = springChain(2, stiffness);
  const jac = history("jacobi", chain.reduced, chain.reducedLoad);
  const gs = history("seidel", chain.reduced, chain.reducedLoad);
  const stoppedJ = jacobi(chain.reduced, chain.reducedLoad);
  const stoppedG = gaussSeidel(chain.reduced, chain.reducedLoad);
  const stoppedC = conjugateGradient(chain.reduced, chain.reducedLoad);
  const svg = svgRoot();
  const peak = Math.max(jac[0], gs[0], 1e-8);
  function poly(series, colour) {
    const points = series.slice(0, 30).map((value, i) => {
      const x = 48 + i * 18;
      const y = 40 + (1 - Math.min(value, peak) / peak) * 190;
      return `${x},${y}`;
    }).join(" ");
    svg.append(el("polyline", { points, fill: "none", stroke: colour, "stroke-width": 2 }));
  }
  poly(jac, GREY);
  poly(gs, CYAN);
  text(svg, 24, 268, "Grey Jacobi. Cyan Gauss-Seidel. Residual norm, clipped to the first value.", GREY, 13);
  let refusal = "not run";
  try {
    conjugateGradient([[0, 1], [0, 0]], [1, 1]);
    refusal = "accepted a nonsymmetric matrix";
  } catch (error) {
    refusal = error.message;
  }
  const singular = assembleChain([STIFFNESS_N_PER_M, STIFFNESS_N_PER_M]);
  say(`Stiffness ${formatNumber(stiffness, 0)} N/m. At 100 N/m the free displacements are 0.1 m and 0.2 m.\nStopped Jacobi steps ${stoppedJ.steps}, residual ${formatNumber(stoppedJ.error, 6)}.\nStopped Gauss-Seidel steps ${stoppedG.steps}, residual ${formatNumber(stoppedG.error, 6)}.\nConjugate gradient steps ${stoppedC.steps}, residual ${formatNumber(stoppedC.error, 6)}.\nThe stop is residual norm <= 1e-8. That is a programming tolerance for this toy, not a structural tolerance.\n\nConjugate gradient on a nonsymmetric matrix: ${refusal}\nThe unrestrained chain is singular. classify says '${classifySystem(singular, [0, 0, 10])}' for a load that is not in equilibrium, and '${classifySystem(singular, [-10, 0, 10])}' when the forces balance.\nConjugate gradient is for symmetric positive-definite matrices. It is not a solver for every engineering matrix.`);
}

function quadratureLab() {
  const panels = Number(document.querySelector("#panels").value);
  const exact = 0.2;
  const powers = (t) => t ** 4;
  const trap = trapezoid(powers, 0, 1, panels);
  const simp = panels % 2 === 0 ? simpson(powers, 0, 1, panels) : NaN;
  const gl2 = gaussLegendre(powers, 0, 1, 2);
  const gl3 = gaussLegendre(powers, 0, 1, 3);
  const svg = svgRoot();
  const rows = [
    ["Trapezoid", trap],
    ["Simpson", simp],
    ["Gauss 2", gl2],
    ["Gauss 3", gl3],
    ["Exact", exact],
  ];
  rows.forEach((row, i) => {
    const value = Number.isFinite(row[1]) ? row[1] : 0;
    const width = Math.max(0, Math.min(420, value * 1600));
    svg.append(el("rect", { x: 150, y: 36 + i * 40, width, height: 18, fill: i === 4 ? INK : CYAN }));
    text(svg, 24, 50 + i * 40, row[0], GREY, 14);
  });
  say(`Integral of t^4 from 0 to 1 is 1/5 = 0.2.\nPanels ${panels}.\nTrapezoid ${formatNumber(trap, 6)}, error ${formatNumber(trap - exact, 6)}.\nSimpson ${Number.isFinite(simp) ? formatNumber(simp, 6) : "needs an even panel count"}.\nTwo-point Gauss-Legendre ${formatNumber(gl2, 6)} does not use the panel count. It is exact for polynomials through degree 3, not for t^4.\nThree-point Gauss-Legendre ${formatNumber(gl3, 6)} matches 0.2 for this polynomial because its degree is at most 5.\nThe spring-chain stiffness did not need these rules. A varying section would.`);
}

const drawers = {
  multiply,
  elimination,
  pivoting,
  conditioning,
  least: leastSquares,
  qr: qrLab,
  svd: svdLab,
  eigen: eigenLab,
  modal: modalLab,
  assembly: assemblyLab,
  iterative: iterativeLab,
  quadrature: quadratureLab,
};

function draw() {
  const name = document.body.dataset.lab;
  const drawer = drawers[name];
  if (!drawer) return;
  try {
    drawer();
  } catch (error) {
    say(error.message);
  }
}

document.querySelectorAll("input, select").forEach((node) => node.addEventListener("input", draw));
draw();

if (typeof document !== "undefined") mountLaboratory(document);
