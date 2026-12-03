/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Educational calculations for Course 08. This file does not run CalculiX
   or OpenSeesPy. A number here is produced by the function that names it. */

export const LESSONS = [
  ["00", "From FEM theory to engineering software"],
  ["01", "The complete simulation workflow"],
  ["02", "Element selection and model idealisation"],
  ["03", "Materials, sections and boundary conditions"],
  ["04", "Installing and understanding CalculiX"],
  ["05", "CalculiX input files from first principles"],
  ["06", "Linear static analysis"],
  ["07", "Beam and truss modelling"],
  ["08", "Continuum and shell modelling foundations"],
  ["09", "Buckling and eigenvalue analysis"],
  ["10", "Geometric and material nonlinearity"],
  ["11", "CalculiX output and a result viewer"],
  ["12", "The OpenSeesPy modelling framework"],
  ["13", "Building structural systems"],
  ["14", "Materials and nonlinear structural response"],
  ["15", "Static analysis and model diagnostics"],
  ["16", "Eigenvalue and modal analysis"],
  ["17", "Introductory transient analysis"],
  ["18", "Integrated computational simulation project"],
];

export const E_PA = 200e9;
export const BAR_A_M2 = 0.0005;
export const BAR_L_M = 2;
export const BAR_N_N = 40000;
export const BEAM_SPAN_M = 6;
export const BEAM_LOAD_N = 12000;
export const BEAM_AT_M = 2;
export const WIDTH_M = 0.05;
export const DEPTH_M = 0.2;
export const MASS_KG = 1000;
export const SPRING_N_PER_M = 1e6;
export const STEP_FORCE_N = 1000;
export const PULSE_A = 0.5;
export const PULSE_S = 0.2;
export const YIELD_PA = 250e6;
export const HARDENING_RATIO = 0.02;
export const FRAME_H_M = 3;
export const FRAME_L_M = 4;
export const FRAME_LOAD_N = 10000;
const PIVOT_TOL = 1e-12;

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

export function barExtension(force = BAR_N_N, length = BAR_L_M, modulus = E_PA, area = BAR_A_M2) {
  return force * length / (modulus * area);
}

export function barStress(force = BAR_N_N, area = BAR_A_M2) {
  return force / area;
}

export function secondMoment(width = WIDTH_M, depth = DEPTH_M) {
  return width * depth ** 3 / 12;
}

export function weakSecondMoment(width = WIDTH_M, depth = DEPTH_M) {
  return depth * width ** 3 / 12;
}

export function cantileverTip(length, force, modulus, inertia) {
  return force * length ** 3 / (3 * modulus * inertia);
}

export function eulerPinned(modulus, inertia, length, factor = 1) {
  return Math.PI ** 2 * modulus * inertia / (factor * length) ** 2;
}

function solveLinear(matrix, rhs) {
  const n = rhs.length;
  const table = matrix.map((row, index) => row.concat([rhs[index]]));
  for (let col = 0; col < n; col += 1) {
    let pivotRow = col;
    for (let row = col + 1; row < n; row += 1) {
      if (Math.abs(table[row][col]) > Math.abs(table[pivotRow][col])) pivotRow = row;
    }
    if (Math.abs(table[pivotRow][col]) <= PIVOT_TOL) {
      throw new Error("A free degree of freedom has no stiffness. No spring was added.");
    }
    const hold = table[col];
    table[col] = table[pivotRow];
    table[pivotRow] = hold;
    const pivot = table[col][col];
    for (let j = col; j <= n; j += 1) table[col][j] /= pivot;
    for (let row = 0; row < n; row += 1) {
      if (row === col) continue;
      const factor = table[row][col];
      if (factor === 0) continue;
      for (let j = col; j <= n; j += 1) table[row][j] -= factor * table[col][j];
    }
  }
  return table.map((row) => row[n]);
}

function applySupports(stiffness, applied, prescribed) {
  const free = [];
  for (let dof = 0; dof < applied.length; dof += 1) {
    if (!Object.hasOwn(prescribed, dof)) free.push(dof);
  }
  const reduced = free.map((row) => free.map((col) => stiffness[row][col]));
  const load = free.map((row) => {
    let value = applied[row];
    for (const [key, displacement] of Object.entries(prescribed)) {
      value -= stiffness[row][Number(key)] * displacement;
    }
    return value;
  });
  const freeValues = solveLinear(reduced, load);
  const displacement = applied.map(() => 0);
  for (const [key, value] of Object.entries(prescribed)) displacement[Number(key)] = value;
  free.forEach((dof, slot) => {
    displacement[dof] = freeValues[slot];
  });
  const reaction = stiffness.map((row, index) => row.reduce((sum, value, col) => sum + value * displacement[col], 0) - applied[index]);
  return { displacement, reaction };
}

function empty(size) {
  return Array.from({ length: size }, () => Array(size).fill(0));
}

export function solveTruss(nodes, members, area, modulus, applied, prescribed) {
  const stiffness = empty(nodes.length * 2);
  members.forEach(([start, stop]) => {
    const length = Math.hypot(nodes[stop][0] - nodes[start][0], nodes[stop][1] - nodes[start][1]);
    const cosine = (nodes[stop][0] - nodes[start][0]) / length;
    const sine = (nodes[stop][1] - nodes[start][1]) / length;
    const scale = modulus * area / length;
    const cc = cosine * cosine;
    const ss = sine * sine;
    const cs = cosine * sine;
    const local = [
      [cc, cs, -cc, -cs],
      [cs, ss, -cs, -ss],
      [-cc, -cs, cc, cs],
      [-cs, -ss, cs, ss],
    ];
    const dofs = [2 * start, 2 * start + 1, 2 * stop, 2 * stop + 1];
    for (let row = 0; row < 4; row += 1) {
      for (let col = 0; col < 4; col += 1) stiffness[dofs[row]][dofs[col]] += scale * local[row][col];
    }
  });
  const solved = applySupports(stiffness, applied, prescribed);
  const forces = members.map(([start, stop]) => {
    const length = Math.hypot(nodes[stop][0] - nodes[start][0], nodes[stop][1] - nodes[start][1]);
    const cosine = (nodes[stop][0] - nodes[start][0]) / length;
    const sine = (nodes[stop][1] - nodes[start][1]) / length;
    const stretch = (solved.displacement[2 * stop] - solved.displacement[2 * start]) * cosine
      + (solved.displacement[2 * stop + 1] - solved.displacement[2 * start + 1]) * sine;
    return modulus * area / length * stretch;
  });
  return { ...solved, forces };
}

function beamGlobal(length, cosine, sine, modulus, area, inertia) {
  const axial = modulus * area / length;
  const bend = modulus * inertia;
  const l2 = length * length;
  const l3 = l2 * length;
  const local = [
    [axial, 0, 0, -axial, 0, 0],
    [0, 12 * bend / l3, 6 * bend / l2, 0, -12 * bend / l3, 6 * bend / l2],
    [0, 6 * bend / l2, 4 * bend / length, 0, -6 * bend / l2, 2 * bend / length],
    [-axial, 0, 0, axial, 0, 0],
    [0, -12 * bend / l3, -6 * bend / l2, 0, 12 * bend / l3, -6 * bend / l2],
    [0, 6 * bend / l2, 2 * bend / length, 0, -6 * bend / l2, 4 * bend / length],
  ];
  const transform = empty(6);
  const blocks = [
    [cosine, sine, 0],
    [-sine, cosine, 0],
    [0, 0, 1],
  ];
  for (let block = 0; block < 2; block += 1) {
    for (let i = 0; i < 3; i += 1) {
      for (let j = 0; j < 3; j += 1) transform[3 * block + i][3 * block + j] = blocks[i][j];
    }
  }
  const temp = empty(6);
  for (let i = 0; i < 6; i += 1) {
    for (let j = 0; j < 6; j += 1) {
      let sum = 0;
      for (let k = 0; k < 6; k += 1) sum += local[i][k] * transform[k][j];
      temp[i][j] = sum;
    }
  }
  const out = empty(6);
  for (let i = 0; i < 6; i += 1) {
    for (let j = 0; j < 6; j += 1) {
      let sum = 0;
      for (let k = 0; k < 6; k += 1) sum += transform[k][i] * temp[k][j];
      out[i][j] = sum;
    }
  }
  return out;
}

export function solveBeam(nodes, members, modulus, area, inertia, applied, prescribed) {
  const stiffness = empty(nodes.length * 3);
  members.forEach(([start, stop]) => {
    const dx = nodes[stop][0] - nodes[start][0];
    const dy = nodes[stop][1] - nodes[start][1];
    const length = Math.hypot(dx, dy);
    const element = beamGlobal(length, dx / length, dy / length, modulus, area, inertia);
    const dofs = [0, 1, 2].map((axis) => 3 * start + axis).concat([0, 1, 2].map((axis) => 3 * stop + axis));
    for (let row = 0; row < 6; row += 1) {
      for (let col = 0; col < 6; col += 1) stiffness[dofs[row]][dofs[col]] += element[row][col];
    }
  });
  return applySupports(stiffness, applied, prescribed);
}

export function circularFrequency(stiffness = SPRING_N_PER_M, mass = MASS_KG) {
  return Math.sqrt(stiffness / mass);
}

export function naturalPeriod(stiffness = SPRING_N_PER_M, mass = MASS_KG) {
  return 2 * Math.PI / circularFrequency(stiffness, mass);
}

export function exactStep(force, stiffness, mass, time) {
  const omega = circularFrequency(stiffness, mass);
  return (force / stiffness) * (1 - Math.cos(omega * time));
}

export function newmark(mass, stiffness, forceAt, dt, steps, damping = 0, beta = 0.25, gamma = 0.5) {
  let displacement = 0;
  let velocity = 0;
  let acceleration = (forceAt(0) - damping * velocity - stiffness * displacement) / mass;
  const history = [displacement];
  for (let step = 1; step <= steps; step += 1) {
    const predicted = displacement + dt * velocity + dt * dt * (0.5 - beta) * acceleration;
    const velocityKnown = velocity + dt * (1 - gamma) * acceleration;
    const denominator = mass + damping * gamma * dt + stiffness * beta * dt * dt;
    acceleration = (forceAt(step * dt) - damping * velocityKnown - stiffness * predicted) / denominator;
    displacement = predicted + beta * dt * dt * acceleration;
    velocity = velocityKnown + dt * gamma * acceleration;
    history.push(displacement);
  }
  return history;
}

export function teachingPulse(amplitude, duration, time) {
  if (time < 0 || time > duration) return 0;
  return amplitude * Math.sin(Math.PI * time / duration);
}

export function bilinearHistory(strains, modulus = E_PA, yieldStress = YIELD_PA, ratio = HARDENING_RATIO) {
  const tangent = ratio * modulus;
  const hardening = modulus * tangent / (modulus - tangent);
  let stress = 0;
  let back = 0;
  let previous = strains[0];
  const history = [0];
  for (let index = 1; index < strains.length; index += 1) {
    const strain = strains[index];
    const trial = stress + modulus * (strain - previous);
    const over = Math.abs(trial - back) - yieldStress;
    if (over <= 0) stress = trial;
    else {
      const direction = (trial - back) > 0 ? 1 : -1;
      const plastic = over / (modulus + hardening);
      stress = trial - modulus * plastic * direction;
      back += hardening * plastic * direction;
    }
    history.push(stress);
    previous = strain;
  }
  return { stress: history, tangent };
}

export function newtonCubic(stiffness, cubic, load, tolerance = 1e-12, limit = 20) {
  let unknown = 0;
  const residuals = [];
  for (let step = 0; step < limit; step += 1) {
    const residual = stiffness * unknown + cubic * unknown ** 3 - load;
    residuals.push(residual);
    if (Math.abs(residual) <= tolerance) return { unknown, residuals };
    const slope = stiffness + 3 * cubic * unknown ** 2;
    unknown -= residual / slope;
  }
  throw new Error("The scalar Newton loop did not meet the residual tolerance.");
}

export function parseDeck(text) {
  const keywords = [];
  const nodes = {};
  const elements = [];
  let current = null;
  let elementType = null;
  for (const raw of text.split(/\r?\n/)) {
    const cut = raw.includes("**") ? raw.slice(0, raw.indexOf("**")) : raw;
    const line = cut.trim();
    if (!line) continue;
    if (line.startsWith("*")) {
      const name = line.split(",")[0].trim().toUpperCase();
      keywords.push(name);
      current = name;
      elementType = null;
      if (name === "*ELEMENT") {
        for (const part of line.split(",").slice(1)) {
          if (part.trim().toUpperCase().startsWith("TYPE")) elementType = part.split("=")[1].trim().toUpperCase();
        }
      }
      continue;
    }
    if (current === "*NODE") {
      const numbers = line.split(",").map((part) => part.trim()).filter(Boolean).map(Number);
      nodes[numbers[0]] = numbers.slice(1);
    } else if (current === "*ELEMENT") {
      const numbers = line.split(",").map((part) => part.trim()).filter(Boolean).map(Number);
      elements.push({ type: elementType, id: numbers[0], nodes: numbers.slice(1) });
    }
  }
  return { keywords, nodes, elements };
}

export function snapshot() {
  const truss = solveTruss(
    [[0, 0], [6, 0], [3, 4]],
    [[0, 2], [1, 2], [0, 1]],
    BAR_A_M2,
    E_PA,
    [0, 0, 0, 0, 0, -12000],
    { 0: 0, 1: 0, 3: 0 },
  );
  const inertia = secondMoment();
  const area = WIDTH_M * DEPTH_M;
  const beam = solveBeam(
    [[0, 0], [BEAM_AT_M, 0], [BEAM_SPAN_M, 0]],
    [[0, 1], [1, 2]],
    E_PA,
    area,
    inertia,
    [0, 0, 0, 0, -BEAM_LOAD_N, 0, 0, 0, 0],
    { 0: 0, 1: 0, 7: 0 },
  );
  const frame = solveBeam(
    [[0, 0], [0, FRAME_H_M], [FRAME_L_M, FRAME_H_M], [FRAME_L_M, 0]],
    [[0, 1], [1, 2], [3, 2]],
    E_PA,
    area,
    inertia,
    [0, 0, 0, FRAME_LOAD_N, 0, 0, 0, 0, 0, 0, 0, 0],
    { 0: 0, 1: 0, 2: 0, 9: 0, 10: 0, 11: 0 },
  );
  const half = naturalPeriod() / 2;
  const steps = 20;
  const dt = half / steps;
  const history = newmark(MASS_KG, SPRING_N_PER_M, () => STEP_FORCE_N, dt, steps);
  const pulseSteps = 40;
  const pulseDt = PULSE_S / pulseSteps;
  const pulse = newmark(MASS_KG, SPRING_N_PER_M, (time) => -MASS_KG * teachingPulse(PULSE_A, PULSE_S, time), pulseDt, pulseSteps);
  const material = bilinearHistory([0, 0.002, 0]);
  const newton = newtonCubic(1000, 1000, 100);
  const right = BEAM_SPAN_M - BEAM_AT_M;
  return {
    bar_extension_m: barExtension(),
    bar_stress_pa: barStress(),
    bar_reaction_n: -BAR_N_N,
    truss_rafter_n: truss.forces[0],
    truss_chord_n: truss.forces[2],
    truss_apex_m: truss.displacement[5],
    truss_support_n: truss.reaction[1],
    beam_left_n: beam.reaction[1],
    beam_right_n: beam.reaction[7],
    beam_moment_n_m: BEAM_LOAD_N * BEAM_AT_M * right / BEAM_SPAN_M,
    beam_down_m: -beam.displacement[4],
    beam_closed_down_m: BEAM_LOAD_N * BEAM_AT_M ** 2 * right ** 2 / (3 * E_PA * inertia * BEAM_SPAN_M),
    cantilever_down_m: cantileverTip(2, BEAM_LOAD_N, E_PA, inertia),
    euler_pcr_n: eulerPinned(E_PA, weakSecondMoment(), BAR_L_M),
    omega_rad_s: circularFrequency(),
    period_s: naturalPeriod(),
    exact_half_m: exactStep(STEP_FORCE_N, SPRING_N_PER_M, MASS_KG, half),
    newmark_half_m: history[history.length - 1],
    newmark_dt_s: dt,
    pulse_end_m: pulse[pulse.length - 1],
    pulse_dt_s: pulseDt,
    yield_strain: YIELD_PA / E_PA,
    bilinear_peak_pa: material.stress[1],
    bilinear_unload_pa: material.stress[2],
    bilinear_tangent_pa: material.tangent,
    newton_u_m: newton.unknown,
    newton_residual_n: newton.residuals[newton.residuals.length - 1],
    newton_steps: newton.residuals.length,
    frame_drift_m: frame.displacement[3],
    frame_base_shear_n: frame.reaction[0] + frame.reaction[9],
    hanger_m: barExtension(BEAM_LOAD_N),
  };
}
