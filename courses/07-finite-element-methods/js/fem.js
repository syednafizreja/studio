/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser twin of python/academy_fem. These functions do not run Python.
   The models are linear elastic teaching models, not a building and not a shell. */

import { BENCH, benchDeflectionDownM, benchMomentNm } from "../../../src/mechanics/bench-beam.js";

export const E_PA = BENCH.modulus_Pa;
export const NU = 0.3;
export const BAR_L_M = 2;
export const BAR_A_M2 = 500e-6;
export const BAR_N_N = 40000;
export const BAR_Q_N_PER_M = 20000;
export const BEAM_L_M = BENCH.length_m;
export const BEAM_P_N = 12000;
export const BEAM_A_M = 2;
export const UDL_N_PER_M = BENCH.intensity_N_per_m;
export const WIDTH_M = BENCH.width_m;
export const DEPTH_M = BENCH.depth_m;
export const TRUSS_SPAN_M = 6;
export const TRUSS_HEIGHT_M = 4;
export const TRUSS_P_N = 12000;
export const TRUSS_AREA_M2 = 500e-6;
export const CANTILEVER_L_M = 2;
export const CANTILEVER_P_N = 12000;
export const STRIP_HEIGHT_M = 0.02;
export const STRIP_THICKNESS_M = 0.025;

export const LESSONS = [
  ["00", "What Is the Finite Element Method?"],
  ["01", "Governing Equations and Boundary Conditions"],
  ["02", "From Strong Form to Weak Form"],
  ["03", "Shape Functions and Interpolation"],
  ["04", "Deriving the One-Dimensional Bar Element"],
  ["05", "Element Assembly and Global Stiffness"],
  ["06", "Boundary Conditions and Solving the System"],
  ["07", "Two-Dimensional Truss Elements"],
  ["08", "Euler-Bernoulli Beam Elements"],
  ["09", "Numerical Integration and Gauss Quadrature"],
  ["10", "Two-Dimensional Continuum Mechanics Foundations"],
  ["11", "Constant Strain Triangle Element"],
  ["12", "Mesh Generation and Gmsh Integration"],
  ["13", "Finite Element Solver Architecture and Post-Processing"],
  ["14", "Verification, Validation and Mesh Convergence"],
  ["15", "Common FEM Errors and Advanced Limitations"],
  ["16", "Integrated Project: Build and Verify a Finite Element Solver"],
];

export function secondMoment() {
  return WIDTH_M * DEPTH_M ** 3 / 12;
}

export function flexuralRigidity() {
  return E_PA * secondMoment();
}

function zeros(count) {
  return Array.from({ length: count }, () => Array(count).fill(0));
}

function matvec(matrix, vector) {
  return matrix.map((row) => row.reduce((sum, value, index) => sum + value * vector[index], 0));
}

function matmul(left, right) {
  const inner = right.length;
  return left.map((row) => right[0].map((_, col) => {
    let total = 0;
    for (let k = 0; k < inner; k += 1) total += row[k] * right[k][col];
    return total;
  }));
}

function transpose(matrix) {
  return matrix[0].map((_, col) => matrix.map((row) => row[col]));
}

function scaleMatrix(matrix, factor) {
  return matrix.map((row) => row.map((value) => factor * value));
}

function addElement(stiffness, dofs, element) {
  dofs.forEach((globalI, localI) => {
    dofs.forEach((globalJ, localJ) => {
      stiffness[globalI][globalJ] += element[localI][localJ];
    });
  });
}

export function solveLinear(matrix, rhs) {
  const count = rhs.length;
  let scale = 0;
  matrix.forEach((row) => row.forEach((value) => { scale = Math.max(scale, Math.abs(value)); }));
  const augmented = matrix.map((row, index) => row.slice().concat(rhs[index]));
  for (let col = 0; col < count; col += 1) {
    let pivotRow = col;
    for (let row = col + 1; row < count; row += 1) {
      if (Math.abs(augmented[row][col]) > Math.abs(augmented[pivotRow][col])) pivotRow = row;
    }
    const pivot = augmented[pivotRow][col];
    if (Math.abs(pivot) <= 1e-12 * Math.max(1, scale)) {
      throw new Error("The reduced stiffness is singular. No artificial spring is added.");
    }
    if (pivotRow !== col) {
      const swap = augmented[col];
      augmented[col] = augmented[pivotRow];
      augmented[pivotRow] = swap;
    }
    for (let row = col + 1; row < count; row += 1) {
      const factor = augmented[row][col] / augmented[col][col];
      for (let index = col; index <= count; index += 1) augmented[row][index] -= factor * augmented[col][index];
    }
  }
  const solution = Array(count).fill(0);
  for (let row = count - 1; row >= 0; row -= 1) {
    let total = augmented[row][count];
    for (let col = row + 1; col < count; col += 1) total -= augmented[row][col] * solution[col];
    solution[row] = total / augmented[row][row];
  }
  return solution;
}

function solveSystem(stiffness, force, prescribed) {
  const count = force.length;
  const free = [];
  for (let dof = 0; dof < count; dof += 1) if (!Object.hasOwn(prescribed, dof)) free.push(dof);
  const reduced = free.map((row) => free.map((col) => stiffness[row][col]));
  const reducedForce = free.map((row) => {
    let value = force[row];
    Object.entries(prescribed).forEach(([col, imposed]) => { value -= stiffness[row][Number(col)] * imposed; });
    return value;
  });
  const freeValues = free.length ? solveLinear(reduced, reducedForce) : [];
  const displacement = Array(count).fill(0);
  Object.entries(prescribed).forEach(([dof, imposed]) => { displacement[Number(dof)] = imposed; });
  free.forEach((dof, local) => { displacement[dof] = freeValues[local]; });
  const reaction = matvec(stiffness, displacement).map((value, dof) => value - force[dof]);
  return { displacement, reaction };
}

export function barShape(xM, lengthM) {
  const ratio = xM / lengthM;
  return [1 - ratio, ratio];
}

export function quadraticShape(xM, lengthM) {
  const ratio = xM / lengthM;
  return [(1 - ratio) * (1 - 2 * ratio), 4 * ratio * (1 - ratio), ratio * (2 * ratio - 1)];
}

function hermite(xi, lengthM) {
  return [
    0.25 * (2 - 3 * xi + xi ** 3),
    lengthM * (1 - xi - xi ** 2 + xi ** 3) / 8,
    0.25 * (2 + 3 * xi - xi ** 3),
    lengthM * (-1 - xi + xi ** 2 + xi ** 3) / 8,
  ];
}

function hermiteCurvature(xi, lengthM) {
  const scale = 4 / (lengthM * lengthM);
  return [
    scale * (1.5 * xi),
    scale * (lengthM * (-2 + 6 * xi) / 8),
    scale * (-1.5 * xi),
    scale * (lengthM * (2 + 6 * xi) / 8),
  ];
}

export function gaussLegendre(points) {
  if (points === 1) return [[0, 2]];
  if (points === 2) {
    const place = 1 / Math.sqrt(3);
    return [[-place, 1], [place, 1]];
  }
  const place = Math.sqrt(0.6);
  return [[-place, 5 / 9], [0, 8 / 9], [place, 5 / 9]];
}

export function barStiffness(lengthM) {
  const value = E_PA * BAR_A_M2 / lengthM;
  return [[value, -value], [-value, value]];
}

function beamStiffness(lengthM) {
  const factor = flexuralRigidity() / lengthM ** 3;
  const raw = [
    [12, 6 * lengthM, -12, 6 * lengthM],
    [6 * lengthM, 4 * lengthM ** 2, -6 * lengthM, 2 * lengthM ** 2],
    [-12, -6 * lengthM, 12, -6 * lengthM],
    [6 * lengthM, 2 * lengthM ** 2, -6 * lengthM, 4 * lengthM ** 2],
  ];
  return raw.map((row) => row.map((value) => factor * value));
}

function beamUniform(forcePerM, lengthM) {
  return [forcePerM * lengthM / 2, forcePerM * lengthM ** 2 / 12, forcePerM * lengthM / 2, -forcePerM * lengthM ** 2 / 12];
}

export function hermiteShape(xi, lengthM) {
  return hermite(xi, lengthM);
}

export function eulerBernoulliStiffness(lengthM) {
  return beamStiffness(lengthM);
}

export function consistentUniformLoad(forcePerM, lengthM) {
  return beamUniform(forcePerM, lengthM).slice();
}

// (w_h - w_exact)^2 is degree 8 on each element. Five-point Gauss-Legendre integrates polynomials through degree 9 exactly.
const GAUSS5 = (() => {
  const root70 = Math.sqrt(70);
  const low = Math.sqrt(5 - 2 * Math.sqrt(10 / 7)) / 3;
  const high = Math.sqrt(5 + 2 * Math.sqrt(10 / 7)) / 3;
  const weightLow = (322 + 13 * root70) / 900;
  const weightHigh = (322 - 13 * root70) / 900;
  return [
    [-high, weightHigh],
    [-low, weightLow],
    [0, 128 / 225],
    [low, weightLow],
    [high, weightHigh],
  ];
})();

export function assembleBar(elements, forcePerM, tipForce) {
  const elementLength = BAR_L_M / elements;
  const stiffness = zeros(elements + 1);
  const force = Array(elements + 1).fill(0);
  const share = forcePerM * elementLength / 2;
  for (let index = 0; index < elements; index += 1) {
    addElement(stiffness, [index, index + 1], barStiffness(elementLength));
    force[index] += share;
    force[index + 1] += share;
  }
  force[elements] += tipForce;
  return solveSystem(stiffness, force, { 0: 0 });
}

export function trussModel(loadN = TRUSS_P_N) {
  const nodes = [[0, 0], [TRUSS_SPAN_M, 0], [TRUSS_SPAN_M / 2, TRUSS_HEIGHT_M]];
  const members = [[0, 2], [1, 2], [0, 1]];
  const stiffness = zeros(6);
  const force = Array(6).fill(0);
  members.forEach(([i, j]) => {
    const [x1, y1] = nodes[i];
    const [x2, y2] = nodes[j];
    const dx = x2 - x1;
    const dy = y2 - y1;
    const length = Math.hypot(dx, dy);
    const c = dx / length;
    const s = dy / length;
    const scale = E_PA * TRUSS_AREA_M2 / length;
    const cc = c * c;
    const ss = s * s;
    const cs = c * s;
    const element = scaleMatrix([[cc, cs, -cc, -cs], [cs, ss, -cs, -ss], [-cc, -cs, cc, cs], [-cs, -ss, cs, ss]], scale);
    addElement(stiffness, [2 * i, 2 * i + 1, 2 * j, 2 * j + 1], element);
  });
  force[5] = -loadN;
  const solved = solveSystem(stiffness, force, { 0: 0, 1: 0, 3: 0 });
  const forces = members.map(([i, j]) => {
    const [x1, y1] = nodes[i];
    const [x2, y2] = nodes[j];
    const dx = x2 - x1;
    const dy = y2 - y1;
    const length = Math.hypot(dx, dy);
    const c = dx / length;
    const s = dy / length;
    const u1 = solved.displacement[2 * i];
    const v1 = solved.displacement[2 * i + 1];
    const u2 = solved.displacement[2 * j];
    const v2 = solved.displacement[2 * j + 1];
    return E_PA * TRUSS_AREA_M2 * (c * (u2 - u1) + s * (v2 - v1)) / length;
  });
  return {
    rafterN: forces[0],
    chordN: forces[2],
    ayN: solved.reaction[1],
    byN: solved.reaction[3],
    apexDownM: -solved.displacement[5],
    forcesN: forces,
    reactionN: solved.reaction,
  };
}

function solveBeam(spans, prescribed, applied, uniform) {
  const positions = [0];
  spans.forEach((span) => positions.push(positions[positions.length - 1] + span));
  const stiffness = zeros(2 * positions.length);
  const force = Array(2 * positions.length).fill(0);
  spans.forEach((span, index) => {
    addElement(stiffness, [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3], beamStiffness(span));
    if (uniform) {
      beamUniform(uniform, span).forEach((value, local) => { force[2 * index + local] += value; });
    }
  });
  Object.entries(applied || {}).forEach(([node, value]) => { force[2 * Number(node)] += value; });
  const solved = solveSystem(stiffness, force, prescribed);
  solved.positions = positions;
  solved.spans = spans;
  return solved;
}

function sampleBeam(solved, xM) {
  for (let index = 0; index < solved.spans.length; index += 1) {
    const left = solved.positions[index];
    const right = solved.positions[index + 1];
    if (xM <= right + 1e-12) {
      const xi = 2 * (xM - left) / solved.spans[index] - 1;
      const nodal = solved.displacement.slice(2 * index, 2 * index + 4);
      return hermite(xi, solved.spans[index]).reduce((sum, shape, local) => sum + shape * nodal[local], 0);
    }
  }
  throw new Error("x is outside the beam.");
}

function momentAt(solved, xM) {
  for (let index = 0; index < solved.spans.length; index += 1) {
    const right = solved.positions[index + 1];
    if (xM <= right + 1e-12) {
      const xi = 2 * (xM - solved.positions[index]) / solved.spans[index] - 1;
      const nodal = solved.displacement.slice(2 * index, 2 * index + 4);
      const curvature = hermiteCurvature(xi, solved.spans[index]);
      const second = curvature.reduce((sum, value, local) => sum + value * nodal[local], 0);
      return flexuralRigidity() * second;
    }
  }
  throw new Error("x is outside the beam.");
}

export function classroomBeam() {
  const solved = solveBeam([BEAM_A_M, BEAM_L_M - BEAM_A_M], { 0: 0, 4: 0 }, { 1: -BEAM_P_N }, 0);
  return {
    downM: -sampleBeam(solved, BEAM_A_M),
    leftN: solved.reaction[0],
    rightN: solved.reaction[4],
    momentNm: momentAt(solved, BEAM_A_M),
  };
}

export function cantilever() {
  const stiffness = zeros(4);
  const force = [0, 0, -CANTILEVER_P_N, 0];
  addElement(stiffness, [0, 1, 2, 3], beamStiffness(CANTILEVER_L_M));
  const solved = solveSystem(stiffness, force, { 0: 0, 1: 0 });
  return { downM: -solved.displacement[2], rotationRad: -solved.displacement[3], reactionN: solved.reaction[0] };
}

function udlSolved(elements) {
  if (!Number.isInteger(elements) || elements < 1 || elements > 64) {
    throw new RangeError("elements must be an integer from 1 to 64");
  }
  const span = BEAM_L_M / elements;
  return solveBeam(Array(elements).fill(span), { 0: 0, [2 * elements]: 0 }, {}, -UDL_N_PER_M);
}

export function udlDownM(elements, placeM) {
  return -sampleBeam(udlSolved(elements), placeM);
}

export function udlMomentNm(elements, placeM) {
  return momentAt(udlSolved(elements), placeM);
}

export function udlAt(elements, placeM) {
  return udlDownM(elements, placeM);
}

export function udlFieldReport(elements) {
  const solved = udlSolved(elements);
  const rigidity = flexuralRigidity();
  let square = 0;
  let exactSquare = 0;
  let curveSquare = 0;
  let exactCurveSquare = 0;
  solved.spans.forEach((span, index) => {
    const origin = solved.positions[index];
    const jacobian = span / 2;
    GAUSS5.forEach(([xi, weight]) => {
      const place = origin + (xi + 1) * jacobian;
      const got = -sampleBeam(solved, place);
      const exact = exactUdlDown(place);
      const measure = weight * jacobian;
      const gap = got - exact;
      square += gap * gap * measure;
      exactSquare += exact * exact * measure;
      const curve = momentAt(solved, place) / rigidity;
      const exactCurve = benchMomentNm(place, UDL_N_PER_M, BEAM_L_M) / rigidity;
      const curveGap = curve - exactCurve;
      curveSquare += curveGap * curveGap * measure;
      exactCurveSquare += exactCurve * exactCurve * measure;
    });
  });
  const fixed = new Set([0, 2 * elements]);
  let freeResidualN = 0;
  solved.reaction.forEach((value, dof) => {
    if (!fixed.has(dof)) freeResidualN = Math.max(freeResidualN, Math.abs(value));
  });
  return {
    elements,
    relativeL2: Math.sqrt(square / exactSquare),
    relativeEnergy: Math.sqrt(curveSquare / exactCurveSquare),
    midDownM: -sampleBeam(solved, BEAM_L_M / 2),
    exactMidM: exactUdlDown(BEAM_L_M / 2),
    leftReactionN: solved.reaction[0],
    rightReactionN: solved.reaction[2 * elements],
    freeResidualN,
    leftDownM: -solved.displacement[0],
    rightDownM: -solved.displacement[2 * elements],
  };
}

export function exactUdlDown(placeM) {
  return benchDeflectionDownM(placeM, UDL_N_PER_M, BEAM_L_M);
}

export function beamPoints(which, elements = 4) {
  let solved;
  if (which === "cantilever") {
    const stiffness = zeros(4);
    const force = [0, 0, -CANTILEVER_P_N, 0];
    addElement(stiffness, [0, 1, 2, 3], beamStiffness(CANTILEVER_L_M));
    solved = solveSystem(stiffness, force, { 0: 0, 1: 0 });
    solved.positions = [0, CANTILEVER_L_M];
    solved.spans = [CANTILEVER_L_M];
  } else if (which === "classroom") {
    solved = solveBeam([BEAM_A_M, BEAM_L_M - BEAM_A_M], { 0: 0, 4: 0 }, { 1: -BEAM_P_N }, 0);
  } else if (which === "wrong") {
    solved = solveBeam([BEAM_A_M, BEAM_L_M - BEAM_A_M], { 0: 0, 2: 0 }, { 1: -BEAM_P_N }, 0);
  } else {
    const span = BEAM_L_M / elements;
    solved = solveBeam(Array(elements).fill(span), { 0: 0, [2 * elements]: 0 }, {}, -UDL_N_PER_M);
  }
  const end = solved.positions[solved.positions.length - 1];
  const points = [];
  for (let step = 0; step <= 24; step += 1) points.push([end * step / 24, sampleBeam(solved, end * step / 24)]);
  return points;
}

export function wrongSupport() {
  const solved = solveBeam([BEAM_A_M, BEAM_L_M - BEAM_A_M], { 0: 0, 2: 0 }, { 1: -BEAM_P_N }, 0);
  return { tipDownM: -solved.displacement[4], leftN: solved.reaction[0], loadNodeN: solved.reaction[2] };
}

export function planeStress(modulus = E_PA, poisson = NU) {
  const factor = modulus / (1 - poisson * poisson);
  return [[factor, factor * poisson, 0], [factor * poisson, factor, 0], [0, 0, factor * (1 - poisson) / 2]];
}

export function planeStrain(modulus = E_PA, poisson = NU) {
  const factor = modulus / ((1 + poisson) * (1 - 2 * poisson));
  return [
    [factor * (1 - poisson), factor * poisson, 0],
    [factor * poisson, factor * (1 - poisson), 0],
    [0, 0, factor * (1 - 2 * poisson) / 2],
  ];
}

function triangleGeometry(points) {
  const [[x1, y1], [x2, y2], [x3, y3]] = points;
  const twice = (x2 - x1) * (y3 - y1) - (x3 - x1) * (y2 - y1);
  if (twice <= 0) throw new Error("Triangle nodes must run anticlockwise.");
  return {
    area: 0.5 * twice,
    bx: [y2 - y3, y3 - y1, y1 - y2],
    cy: [x3 - x2, x1 - x3, x2 - x1],
  };
}

function strainDisplacement(points) {
  const { area, bx, cy } = triangleGeometry(points);
  const factor = 1 / (2 * area);
  const matrix = [Array(6).fill(0), Array(6).fill(0), Array(6).fill(0)];
  for (let node = 0; node < 3; node += 1) {
    matrix[0][2 * node] = factor * bx[node];
    matrix[1][2 * node + 1] = factor * cy[node];
    matrix[2][2 * node] = factor * cy[node];
    matrix[2][2 * node + 1] = factor * bx[node];
  }
  return { matrix, area };
}

function cstKe(points, thickness) {
  const { matrix, area } = strainDisplacement(points);
  const product = matmul(transpose(matrix), matmul(planeStress(), matrix));
  return scaleMatrix(product, thickness * area);
}

function cstStress(points, displacement) {
  const { matrix } = strainDisplacement(points);
  return matvec(planeStress(), matvec(matrix, displacement));
}

export function rectangleMesh(lengthM, heightM, columns, rows) {
  const nodes = [];
  const across = columns + 1;
  for (let row = 0; row <= rows; row += 1) {
    for (let column = 0; column <= columns; column += 1) {
      nodes.push([lengthM * column / columns, heightM * row / rows]);
    }
  }
  const triangles = [];
  for (let row = 0; row < rows; row += 1) {
    for (let column = 0; column < columns; column += 1) {
      const bottomLeft = row * across + column;
      const bottomRight = bottomLeft + 1;
      const topLeft = bottomLeft + across;
      const topRight = topLeft + 1;
      triangles.push([bottomLeft, bottomRight, topRight]);
      triangles.push([bottomLeft, topRight, topLeft]);
    }
  }
  return { nodes, triangles };
}

function continuum(mesh, thickness, prescribed, extraForce) {
  const stiffness = zeros(2 * mesh.nodes.length);
  const force = Array(2 * mesh.nodes.length).fill(0);
  mesh.triangles.forEach((triangle) => {
    const points = triangle.map((node) => mesh.nodes[node]);
    const dofs = triangle.flatMap((node) => [2 * node, 2 * node + 1]);
    addElement(stiffness, dofs, cstKe(points, thickness));
  });
  Object.entries(extraForce || {}).forEach(([dof, value]) => { force[Number(dof)] += value; });
  return solveSystem(stiffness, force, prescribed);
}

function elementStresses(mesh, displacement) {
  return mesh.triangles.map((triangle) => {
    const points = triangle.map((node) => mesh.nodes[node]);
    const local = triangle.flatMap((node) => [displacement[2 * node], displacement[2 * node + 1]]);
    return cstStress(points, local);
  });
}

export function patchStress() {
  const mesh = rectangleMesh(BAR_L_M, STRIP_HEIGHT_M, 1, 1);
  const strainX = BAR_N_N / (E_PA * BAR_A_M2);
  const prescribed = {};
  mesh.nodes.forEach(([x, y], index) => {
    prescribed[2 * index] = strainX * x;
    prescribed[2 * index + 1] = -NU * strainX * y;
  });
  const solved = continuum(mesh, STRIP_THICKNESS_M, prescribed, {});
  return elementStresses(mesh, solved.displacement)[0];
}

export function cstTip(columns, rows = 2) {
  const mesh = rectangleMesh(CANTILEVER_L_M, DEPTH_M, columns, rows);
  const across = columns + 1;
  const prescribed = {};
  for (let row = 0; row <= rows; row += 1) {
    const node = row * across;
    prescribed[2 * node] = 0;
    prescribed[2 * node + 1] = 0;
  }
  const share = CANTILEVER_P_N / (rows + 1);
  const force = {};
  for (let row = 0; row <= rows; row += 1) force[2 * (row * across + columns) + 1] = -share;
  const solved = continuum(mesh, WIDTH_M, prescribed, force);
  return -solved.displacement[2 * (Math.floor(rows / 2) * across + columns) + 1];
}

function gaussQuadratic(points) {
  return gaussLegendre(points).reduce((sum, [place, weight]) => sum + weight * place * place, 0);
}

function matrixGap(left, right) {
  let gap = 0;
  left.forEach((row, i) => row.forEach((value, j) => { gap = Math.max(gap, Math.abs(value - right[i][j])); }));
  return gap;
}

export function formatNumber(value, digits = 4) {
  if (!Number.isFinite(value)) return "not a finite number";
  const abs = Math.abs(value);
  if (abs !== 0 && (abs < 1e-3 || abs >= 1e5)) return value.toExponential(digits);
  return value.toFixed(digits);
}

export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function checklist() {
  return ["geometry", "material", "loads", "boundary conditions", "analysis type", "output"];
}

export function snapshot() {
  const endLoad = assembleBar(2, 0, BAR_N_N);
  const distributed = assembleBar(2, BAR_Q_N_PER_M, 0);
  const three = assembleBar(3, 0, BAR_N_N);
  const truss = trussModel();
  const beam = classroomBeam();
  const tip = cantilever();
  const wrong = wrongSupport();
  const patch = patchStress();
  const rigidPoints = [[0, 0], [1, 0], [0, 1]];
  const rigid = cstStress(rigidPoints, [0.001, -0.002, 0.001, -0.002, 0.001, -0.002]);
  const reduced = [[2e8, -1e8], [-1e8, 1e8]];
  const trace = reduced[0][0] + reduced[1][1];
  const determinant = reduced[0][0] * reduced[1][1] - reduced[0][1] * reduced[1][0];
  const root = Math.sqrt(trace * trace - 4 * determinant);
  const low = (trace - root) / 2;
  const high = (trace + root) / 2;
  const derivative = [-1, 1];
  const gaussBar = [[0, 0], [0, 0]];
  gaussLegendre(1).forEach(([, weight]) => {
    const scale = weight * E_PA * BAR_A_M2 * 0.5;
    for (let row = 0; row < 2; row += 1) {
      for (let col = 0; col < 2; col += 1) gaussBar[row][col] += scale * derivative[row] * derivative[col];
    }
  });
  const closedBar = barStiffness(1);
  const beamClosed = beamStiffness(2);
  const beamGauss = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]];
  gaussLegendre(2).forEach(([place, weight]) => {
    const curvature = hermiteCurvature(place, 2);
    const scale = weight * flexuralRigidity();
    for (let row = 0; row < 4; row += 1) {
      for (let col = 0; col < 4; col += 1) beamGauss[row][col] += scale * curvature[row] * curvature[col];
    }
  });
  const mesh = rectangleMesh(BAR_L_M, STRIP_HEIGHT_M, 2, 1);
  const quarter = 1.5;
  const exactQuarter = UDL_N_PER_M * quarter * (BEAM_L_M ** 3 - 2 * BEAM_L_M * quarter ** 2 + quarter ** 3) / (24 * flexuralRigidity());
  const oneElement = (() => {
    const xi = 2 * BEAM_A_M / BEAM_L_M - 1;
    const shapes = hermite(xi, BEAM_L_M);
    const elementForce = shapes.map((shape) => -BEAM_P_N * shape);
    const stiffness = zeros(4);
    addElement(stiffness, [0, 1, 2, 3], beamStiffness(BEAM_L_M));
    const solved = solveSystem(stiffness, elementForce, { 0: 0, 2: 0 });
    solved.positions = [0, BEAM_L_M];
    solved.spans = [BEAM_L_M];
    return { downM: -sampleBeam(solved, BEAM_A_M), momentNm: momentAt(solved, BEAM_A_M), leftN: solved.reaction[0] };
  })();
  const loaded = (() => {
    const strip = rectangleMesh(BAR_L_M, STRIP_HEIGHT_M, 1, 1);
    const solved = continuum(strip, STRIP_THICKNESS_M, { 0: 0, 1: 0, 4: 0 }, { 2: BAR_N_N / 2, 6: BAR_N_N / 2 });
    return elementStresses(strip, solved.displacement)[0];
  })();
  return {
    bar_nodes: 3,
    bar_extension_m: BAR_N_N * BAR_L_M / (E_PA * BAR_A_M2),
    bar_stress_pa: BAR_N_N / BAR_A_M2,
    bar_strain: BAR_N_N / (E_PA * BAR_A_M2),
    bar_u1_m: endLoad.displacement[1],
    bar_u2_m: endLoad.displacement[2],
    bar_reaction_n: endLoad.reaction[0],
    distributed_mid_m: distributed.displacement[1],
    distributed_tip_m: distributed.displacement[2],
    three_u1_m: three.displacement[1],
    three_tip_m: three.displacement[3],
    ke_n_per_m: closedBar[0][0],
    gauss_bar_gap_n_per_m: matrixGap(closedBar, gaussBar),
    lambda_low_n_per_m: low,
    lambda_high_n_per_m: high,
    condition: high / low,
    shape_sum: barShape(0.3, 1).reduce((sum, value) => sum + value, 0),
    quadratic_shape_sum: quadraticShape(0.4, 2).reduce((sum, value) => sum + value, 0),
    quadratic_one_point_error: 2 / 3 - gaussQuadratic(1),
    quadratic_two_point_error: 2 / 3 - gaussQuadratic(2),
    truss_rafter_n: truss.rafterN,
    truss_chord_n: truss.chordN,
    truss_ay_n: truss.ayN,
    truss_by_n: truss.byN,
    truss_apex_down_m: truss.apexDownM,
    cantilever_down_m: tip.downM,
    cantilever_rotation_rad: tip.rotationRad,
    cantilever_reaction_n: tip.reactionN,
    beam_down_m: beam.downM,
    beam_left_n: beam.leftN,
    beam_right_n: beam.rightN,
    beam_moment_n_m: beam.momentNm,
    beam_gauss_gap: matrixGap(beamClosed, beamGauss),
    one_element_down_m: oneElement.downM,
    one_element_moment_n_m: oneElement.momentNm,
    one_element_left_n: oneElement.leftN,
    udl_quarter_exact_down_m: exactQuarter,
    udl_quarter_1_down_m: udlAt(1, quarter),
    udl_quarter_2_down_m: udlAt(2, quarter),
    udl_quarter_4_down_m: udlAt(4, quarter),
    wrong_tip_down_m: wrong.tipDownM,
    wrong_left_n: wrong.leftN,
    wrong_load_node_n: wrong.loadNodeN,
    plane_stress_d11_pa: planeStress()[0][0],
    plane_strain_d11_pa: planeStrain()[0][0],
    patch_sigma_x_pa: patch[0],
    patch_sigma_y_pa: patch[1],
    loaded_sigma_x_pa: loaded[0],
    loaded_sigma_y_pa: loaded[1],
    rigid_stress_pa: Math.abs(rigid[0]) + Math.abs(rigid[1]) + Math.abs(rigid[2]),
    cst_tip_2_down_m: cstTip(2, 2),
    cst_tip_4_down_m: cstTip(4, 2),
    cst_tip_8_down_m: cstTip(8, 2),
    mesh_nodes: mesh.nodes.length,
    mesh_triangles: mesh.triangles.length,
    jacobian_m: 0.5,
  };
}
