/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching models for Course 07. The same relations are in python/fem.py.
   These functions are JavaScript. They do not run Python. */

export const E_PA = 200.0e9;
export const NU = 0.3;
export const BAR_L_M = 2;
export const BAR_A_M2 = 500.0e-6;
export const BAR_N_N = 40000;
export const BAR_ELEMENTS = 2;
export const BEAM_L_M = 6;
export const BEAM_P_N = 12000;
export const BEAM_A_M = 2;
export const UDL_N_PER_M = 4000;
export const WIDTH_M = 0.05;
export const DEPTH_M = 0.2;
export const MEMBER_B = [6, 4, 0];

export const LESSONS = [
  ["00", "What Is the Finite Element Method?"],
  ["01", "What you need from Courses 01 to 06"],
  ["02", "The strong form of a continuous bar"],
  ["03", "The weak form"],
  ["04", "Interpolation and shape functions"],
  ["05", "Element stiffness"],
  ["06", "Assembly"],
  ["07", "Boundary conditions and reactions"],
  ["08", "Numerical integration"],
  ["09", "Stress and strain recovery"],
  ["10", "The beam element"],
  ["11", "A load between nodes"],
  ["12", "Mesh refinement"],
  ["13", "A converged answer to the wrong problem"],
  ["14", "Verification"],
  ["15", "From a mesh to an analysis"],
  ["16", "Your first finite element solver"],
];

export function secondMomentM4(width = WIDTH_M, depth = DEPTH_M) {
  if (width <= 0 || depth <= 0) throw new Error("Width and depth must be positive.");
  return width * depth ** 3 / 12;
}

export function flexuralRigidity(modulus = E_PA) {
  return modulus * secondMomentM4();
}

export function barExtensionM(force = BAR_N_N, length = BAR_L_M, area = BAR_A_M2, modulus = E_PA) {
  if (length <= 0 || area <= 0 || modulus <= 0) throw new Error("Length, area, and modulus must be positive.");
  return force * length / (modulus * area);
}

export function barStressPa(force = BAR_N_N, area = BAR_A_M2) {
  if (area <= 0) throw new Error("Area must be positive.");
  return force / area;
}

export function barStrain(force = BAR_N_N, area = BAR_A_M2, modulus = E_PA) {
  if (modulus <= 0) throw new Error("Modulus must be positive.");
  return barStressPa(force, area) / modulus;
}

function zeros(n) {
  return Array.from({ length: n }, () => Array(n).fill(0));
}

function matvec(matrix, vector) {
  return matrix.map((row) => row.reduce((sum, value, index) => sum + value * vector[index], 0));
}

function maxAbs(values) {
  return values.reduce((best, value) => Math.max(best, Math.abs(value)), 0);
}

export function solveLinear(matrix, rhs) {
  const n = rhs.length;
  if (n === 0) return [];
  const augmented = matrix.map((row, index) => [...row, rhs[index]]);
  for (let col = 0; col < n; col += 1) {
    let pivot = col;
    for (let row = col + 1; row < n; row += 1) {
      if (Math.abs(augmented[row][col]) > Math.abs(augmented[pivot][col])) pivot = row;
    }
    if (Math.abs(augmented[pivot][col]) <= 1e-18) throw new Error("The reduced system is singular.");
    [augmented[col], augmented[pivot]] = [augmented[pivot], augmented[col]];
    const scale = augmented[col][col];
    for (let j = col; j <= n; j += 1) augmented[col][j] /= scale;
    for (let row = 0; row < n; row += 1) {
      if (row === col) continue;
      const factor = augmented[row][col];
      if (factor === 0) continue;
      for (let j = col; j <= n; j += 1) augmented[row][j] -= factor * augmented[col][j];
    }
  }
  return augmented.map((row) => row[n]);
}

export function barShape(xi) {
  if (xi < -1 || xi > 1) throw new Error("xi is outside [-1, 1].");
  return [(1 - xi) / 2, (1 + xi) / 2];
}

export function gaussLegendre(points) {
  if (points === 1) return [[0, 2]];
  if (points === 2) {
    const place = 1 / Math.sqrt(3);
    return [[-place, 1], [place, 1]];
  }
  if (points === 3) {
    const place = Math.sqrt(0.6);
    return [[-place, 5 / 9], [0, 8 / 9], [place, 5 / 9]];
  }
  throw new Error("This course uses one, two, or three Gauss points.");
}

export function integrateGauss(func, points) {
  return gaussLegendre(points).reduce((sum, [xi, weight]) => sum + weight * func(xi), 0);
}

export function barStiffness(modulus, area, length) {
  if (length <= 0 || area <= 0 || modulus <= 0) throw new Error("Length, area, and modulus must be positive.");
  const scale = modulus * area / length;
  return [[scale, -scale], [-scale, scale]];
}

export function barStiffnessGauss(modulus, area, length, points = 1) {
  if (length <= 0) throw new Error("Length must be positive.");
  const strain = [-1 / length, 1 / length];
  const jacobian = length / 2;
  const stiffness = zeros(2);
  for (const [, weight] of gaussLegendre(points)) {
    const factor = modulus * area * weight * jacobian;
    for (let i = 0; i < 2; i += 1) {
      for (let j = 0; j < 2; j += 1) stiffness[i][j] += strain[i] * strain[j] * factor;
    }
  }
  return stiffness;
}

function addElement(stiffness, element, dofs) {
  dofs.forEach((globalI, localI) => {
    dofs.forEach((globalJ, localJ) => {
      stiffness[globalI][globalJ] += element[localI][localJ];
    });
  });
}

function assembleBar(lengths, modulus = E_PA, area = BAR_A_M2) {
  const stiffness = zeros(lengths.length + 1);
  lengths.forEach((length, index) => {
    addElement(stiffness, barStiffness(modulus, area, length), [index, index + 1]);
  });
  return stiffness;
}

function reduceAndSolve(stiffness, force, fixed) {
  const fixedSet = new Set(fixed);
  const free = force.map((_, index) => index).filter((index) => !fixedSet.has(index));
  const reduced = free.map((i) => free.map((j) => stiffness[i][j]));
  const reducedForce = free.map((i) => force[i]);
  const solved = solveLinear(reduced, reducedForce);
  const displacement = force.map(() => 0);
  free.forEach((index, place) => {
    displacement[index] = solved[place];
  });
  const internal = matvec(stiffness, displacement);
  const support = {};
  fixed.forEach((index) => {
    support[index] = internal[index] - force[index];
  });
  const residual = free.reduce((best, index) => Math.max(best, Math.abs(internal[index] - force[index])), 0);
  return { displacement, support, residual };
}

export function twoBar(forceN = BAR_N_N, length = BAR_L_M, elements = BAR_ELEMENTS, modulus = E_PA, area = BAR_A_M2) {
  if (elements < 1) throw new Error("Use at least one element.");
  const piece = length / elements;
  const stiffness = assembleBar(Array(elements).fill(piece), modulus, area);
  const force = Array(elements + 1).fill(0);
  force[force.length - 1] = forceN;
  const solved = reduceAndSolve(stiffness, force, [0]);
  const strain = (solved.displacement.at(-1) - solved.displacement[0]) / length;
  return {
    u: solved.displacement,
    reactionN: solved.support[0],
    residualN: solved.residual,
    strain,
    stressPa: modulus * strain,
    kNPerM: modulus * area / piece,
  };
}

function eigenvalues2(matrix) {
  const trace = matrix[0][0] + matrix[1][1];
  const det = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0];
  const root = Math.sqrt(trace * trace - 4 * det);
  return [(trace - root) / 2, (trace + root) / 2];
}

export function hermite(xi, length) {
  if (length <= 0) throw new Error("Length must be positive.");
  const values = [
    0.25 * (2 - 3 * xi + xi ** 3),
    (length / 8) * (1 - xi - xi ** 2 + xi ** 3),
    0.25 * (2 + 3 * xi - xi ** 3),
    (length / 8) * (-1 - xi + xi ** 2 + xi ** 3),
  ];
  const mapScale = 2 / length;
  const curvature = [
    1.5 * xi * mapScale ** 2,
    (length / 8) * (-2 + 6 * xi) * mapScale ** 2,
    -1.5 * xi * mapScale ** 2,
    (length / 8) * (2 + 6 * xi) * mapScale ** 2,
  ];
  return { values, curvature };
}

export function beamStiffness(rigidity, length) {
  if (length <= 0 || rigidity <= 0) throw new Error("Length and flexural rigidity must be positive.");
  const length2 = length * length;
  const scale = rigidity / (length2 * length);
  return [
    [12 * scale, 6 * length * scale, -12 * scale, 6 * length * scale],
    [6 * length * scale, 4 * length2 * scale, -6 * length * scale, 2 * length2 * scale],
    [-12 * scale, -6 * length * scale, 12 * scale, -6 * length * scale],
    [6 * length * scale, 2 * length2 * scale, -6 * length * scale, 4 * length2 * scale],
  ];
}

export function beamStiffnessGauss(rigidity, length, points = 2) {
  const jacobian = length / 2;
  const stiffness = zeros(4);
  for (const [xi, weight] of gaussLegendre(points)) {
    const { curvature } = hermite(xi, length);
    const factor = rigidity * weight * jacobian;
    for (let i = 0; i < 4; i += 1) {
      for (let j = 0; j < 4; j += 1) stiffness[i][j] += curvature[i] * curvature[j] * factor;
    }
  }
  return stiffness;
}

function elementLengthsThrough(span, stations) {
  const ordered = [...new Set([0, span, ...stations].map((place) => Number(place.toFixed(12))))].sort((a, b) => a - b);
  if (ordered[0] !== 0 || ordered.at(-1) !== span) throw new Error("Stations must lie on the span.");
  return {
    lengths: ordered.slice(0, -1).map((place, index) => ordered[index + 1] - place),
    stations: ordered,
  };
}

function assembleBeam(lengths, rigidity) {
  const stiffness = zeros(2 * (lengths.length + 1));
  lengths.forEach((length, index) => {
    addElement(stiffness, beamStiffness(rigidity, length), [2 * index, 2 * index + 1, 2 * index + 2, 2 * index + 3]);
  });
  return stiffness;
}

function pointLoadVector(lengths, place, forceUp) {
  const force = Array(2 * (lengths.length + 1)).fill(0);
  let cursor = 0;
  for (let index = 0; index < lengths.length; index += 1) {
    const length = lengths[index];
    if (place >= cursor - 1e-12 && place <= cursor + length + 1e-12) {
      const xi = Math.min(1, Math.max(-1, 2 * (place - cursor) / length - 1));
      const { values } = hermite(xi, length);
      values.forEach((value, local) => {
        force[2 * index + local] += forceUp * value;
      });
      return force;
    }
    cursor += length;
  }
  throw new Error("The load is outside the beam.");
}

function saggingMoment(lengths, displacement, rigidity, place) {
  let cursor = 0;
  for (let index = 0; index < lengths.length; index += 1) {
    const length = lengths[index];
    if (place <= cursor + length + 1e-12) {
      let xi = Math.min(1, Math.max(-1, 2 * (place - cursor) / length - 1));
      if (place >= cursor + length - 1e-9 && index < lengths.length - 1) xi = 1;
      const { curvature } = hermite(xi, length);
      const second = curvature.reduce((sum, value, local) => sum + value * displacement[2 * index + local], 0);
      return rigidity * second;
    }
    cursor += length;
  }
  throw new Error("The station is outside the beam.");
}

export function displacementUp(lengths, displacement, place) {
  let cursor = 0;
  for (let index = 0; index < lengths.length; index += 1) {
    const length = lengths[index];
    if (place <= cursor + length + 1e-12) {
      const xi = Math.min(1, Math.max(-1, 2 * (place - cursor) / length - 1));
      const { values } = hermite(xi, length);
      return values.reduce((sum, value, local) => sum + value * displacement[2 * index + local], 0);
    }
    cursor += length;
  }
  throw new Error("The station is outside the beam.");
}

function solveBeam(lengths, force, fixedNodes, rigidity = flexuralRigidity()) {
  const stiffness = assembleBeam(lengths, rigidity);
  const solved = reduceAndSolve(stiffness, force, fixedNodes.map((node) => 2 * node));
  const reactions = {};
  fixedNodes.forEach((node) => {
    reactions[node] = solved.support[2 * node];
  });
  return { ...solved, reactions };
}

export function classroomBeam() {
  const rigidity = flexuralRigidity();
  const mesh = elementLengthsThrough(BEAM_L_M, [BEAM_A_M]);
  const force = pointLoadVector(mesh.lengths, BEAM_A_M, -BEAM_P_N);
  const solved = solveBeam(mesh.lengths, force, [0, mesh.stations.length - 1], rigidity);
  const moment = saggingMoment(mesh.lengths, solved.displacement, rigidity, BEAM_A_M);
  return {
    leftN: solved.reactions[0],
    rightN: solved.reactions[mesh.stations.length - 1],
    momentNm: moment,
    downM: -displacementUp(mesh.lengths, solved.displacement, BEAM_A_M),
    residualN: solved.residual,
    stressPa: moment * (DEPTH_M / 2) / secondMomentM4(),
  };
}

export function oneElementBeam() {
  const rigidity = flexuralRigidity();
  const lengths = [BEAM_L_M];
  const force = pointLoadVector(lengths, BEAM_A_M, -BEAM_P_N);
  const solved = solveBeam(lengths, force, [0, 1], rigidity);
  return {
    downM: -displacementUp(lengths, solved.displacement, BEAM_A_M),
    leftN: solved.reactions[0],
    momentNm: saggingMoment(lengths, solved.displacement, rigidity, BEAM_A_M),
  };
}

export function exactPointDownM() {
  const other = BEAM_L_M - BEAM_A_M;
  return BEAM_P_N * BEAM_A_M ** 2 * other ** 2 / (3 * flexuralRigidity() * BEAM_L_M);
}

export function exactUdlDownM(place, span = BEAM_L_M, load = UDL_N_PER_M) {
  if (place < 0 || place > span) throw new Error("x is outside the span.");
  return load * place * (span ** 3 - 2 * span * place ** 2 + place ** 3) / (24 * flexuralRigidity());
}

function udlForce(lengths, load = UDL_N_PER_M) {
  const force = Array(2 * (lengths.length + 1)).fill(0);
  lengths.forEach((length, index) => {
    const upward = -load;
    const local = [upward * length / 2, upward * length ** 2 / 12, upward * length / 2, -upward * length ** 2 / 12];
    local.forEach((value, offset) => {
      force[2 * index + offset] += value;
    });
  });
  return force;
}

export function udlModel(elements, place = BEAM_L_M / 2) {
  if (elements < 1) throw new Error("Use at least one element.");
  const lengths = Array(elements).fill(BEAM_L_M / elements);
  const solved = solveBeam(lengths, udlForce(lengths), [0, elements]);
  return {
    downM: -displacementUp(lengths, solved.displacement, place),
    leftN: solved.reactions[0],
  };
}

export function wrongSupport() {
  const mesh = elementLengthsThrough(BEAM_L_M, [BEAM_A_M]);
  const loaded = mesh.stations.indexOf(BEAM_A_M);
  const force = pointLoadVector(mesh.lengths, BEAM_A_M, -BEAM_P_N);
  const solved = solveBeam(mesh.lengths, force, [0, loaded]);
  return {
    downM: -displacementUp(mesh.lengths, solved.displacement, BEAM_L_M) + 0,
    leftN: solved.reactions[0],
    loadNodeN: solved.reactions[loaded],
  };
}

function trussStiffness(modulus, area, start, end) {
  const dx = end[0] - start[0];
  const dy = end[1] - start[1];
  const length = Math.hypot(dx, dy);
  const cosine = dx / length;
  const sine = dy / length;
  const scale = modulus * area / length;
  const c2 = cosine * cosine;
  const s2 = sine * sine;
  const cs = cosine * sine;
  const rows = [[c2, cs, -c2, -cs], [cs, s2, -cs, -s2], [-c2, -cs, c2, cs], [-cs, -s2, cs, s2]];
  return rows.map((row) => row.map((value) => scale * value));
}

function matrixGap(left, right) {
  let gap = 0;
  for (let i = 0; i < left.length; i += 1) {
    for (let j = 0; j < left[i].length; j += 1) gap = Math.max(gap, Math.abs(left[i][j] - right[i][j]));
  }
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
  const bar = twoBar();
  const doubled = twoBar(BAR_N_N, BAR_L_M, BAR_ELEMENTS, 2 * E_PA);
  const beam = classroomBeam();
  const single = oneElementBeam();
  const quarter = BEAM_L_M / 4;
  const reduced = [[2 * bar.kNPerM, -bar.kNPerM], [-bar.kNPerM, bar.kNPerM]];
  const [low, high] = eigenvalues2(reduced);
  const length = Math.hypot(...MEMBER_B);
  const closed = barStiffness(E_PA, BAR_A_M2, BAR_L_M / BAR_ELEMENTS);
  const gauss = barStiffnessGauss(E_PA, BAR_A_M2, BAR_L_M / BAR_ELEMENTS, 1);
  const rigidMatrix = trussStiffness(E_PA, BAR_A_M2, [0, 0], [MEMBER_B[0], MEMBER_B[1]]);
  const rigidMotion = Math.max(
    maxAbs(matvec(rigidMatrix, [1, 0, 1, 0])),
    maxAbs(matvec(rigidMatrix, [0, 1, 0, 1])),
  );
  const chain = assembleBar(Array(BAR_ELEMENTS).fill(BAR_L_M / BAR_ELEMENTS));
  return {
    bar_nodes: BAR_ELEMENTS + 1,
    beam_free_dofs: 4,
    bar_extension_m: barExtensionM(),
    bar_stress_pa: barStressPa(),
    bar_strain: barStrain(),
    bar_u1_m: bar.u[1],
    bar_u2_m: bar.u[2],
    bar_reaction_n: bar.reactionN,
    bar_k_n_per_m: bar.kNPerM,
    bar_residual_n: bar.residualN,
    doubled_e_extension_m: doubled.u[2],
    lambda_low_n_per_m: low,
    lambda_high_n_per_m: high,
    condition: high / low,
    gauss_bar_gap_n_per_m: matrixGap(gauss, closed),
    quadratic_one_point_error: Math.abs(integrateGauss((xi) => xi * xi, 1) - 2 / 3),
    quadratic_two_point_error: Math.abs(integrateGauss((xi) => xi * xi, 2) - 2 / 3),
    jacobian_m: (BAR_L_M / BAR_ELEMENTS) / 2,
    beam_left_n: beam.leftN,
    beam_right_n: beam.rightN,
    beam_moment_n_m: beam.momentNm,
    beam_down_m: beam.downM,
    beam_stress_pa: beam.stressPa,
    beam_residual_n: beam.residualN,
    beam_gauss_gap: matrixGap(beamStiffness(flexuralRigidity(), 2), beamStiffnessGauss(flexuralRigidity(), 2, 2)),
    one_element_down_m: single.downM,
    one_element_moment_n_m: single.momentNm,
    one_element_left_n: single.leftN,
    exact_point_down_m: exactPointDownM(),
    udl_exact_down_m: exactUdlDownM(BEAM_L_M / 2),
    udl_1_down_m: udlModel(1).downM,
    udl_2_down_m: udlModel(2).downM,
    udl_4_down_m: udlModel(4).downM,
    udl_left_n: udlModel(2).leftN,
    udl_quarter_exact_down_m: exactUdlDownM(quarter),
    udl_quarter_1_down_m: udlModel(1, quarter).downM,
    udl_quarter_2_down_m: udlModel(2, quarter).downM,
    udl_quarter_4_down_m: udlModel(4, quarter).downM,
    wrong_tip_down_m: wrongSupport().downM,
    wrong_left_n: wrongSupport().leftN,
    wrong_load_node_n: wrongSupport().loadNodeN,
    member_length_m: length,
    member_cosine: MEMBER_B[0] / length,
    member_sine: MEMBER_B[1] / length,
    truss_rigid_n: rigidMotion,
    patch_rigid_n: maxAbs(matvec(chain, [0.002, 0.002, 0.002])),
    patch_loaded_n: bar.residualN,
    shear_modulus_pa: E_PA / (2 * (1 + NU)),
    plane_stress_d11_pa: E_PA / (1 - NU * NU),
    shape_sum: barShape(0).reduce((sum, value) => sum + value, 0),
  };
}
