/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Classroom beam and the deterministic checks. These pages do not run
   Python, scikit-learn, OpenSees, CalculiX, or pymoo. */

export const LESSONS = [
  ["00", "What is engineering optimisation?"],
  ["01", "Design variables, objectives, and constraints"],
  ["02", "Design spaces, units, and scaling"],
  ["03", "Single-variable optimisation"],
  ["04", "Numerical derivatives and sensitivity"],
  ["05", "Gradient-based optimisation"],
  ["06", "Constrained optimisation and KKT conditions"],
  ["07", "Design of experiments"],
  ["08", "Sensitivity analysis"],
  ["09", "Engineering uncertainty"],
  ["10", "Monte Carlo simulation and uncertainty propagation"],
  ["11", "Why surrogate models are needed"],
  ["12", "Gaussian-process regression"],
  ["13", "Surrogate validation and data leakage"],
  ["14", "Acquisition functions and active learning"],
  ["15", "Multi-objective optimisation"],
  ["16", "NSGA-II"],
  ["17", "Robust optimisation and reliability constraints"],
  ["18", "Optimisation with embodied carbon"],
  ["19", "Reading a real surrogate-assisted seismic optimisation study"],
  ["20", "Integrated project"],
];

const G = 9.80665;
const RHO = 7850;
const E = 200e9;
const SPAN = 6;
const LIVE = 40000;
const FACTOR = 1.55;
const B_REF = 0.12;
const D_REF = 0.3;
const B_MIN = 0.08;
const B_MAX = 0.24;
const D_MIN = 0.16;
const D_MAX = 0.55;
const STRESS_LIMIT = 120;
const KAPPA = 1.96;
const GP_LENGTH = 0.08;
const GP_NOISE = 1e-6;
const COVERAGE = [
  [90, 92, 6],
  [100, 101, 4],
  [88, 90, 5],
  [110, 108, 7],
  [95, 97, 3],
  [102, 100, 8],
  [80, 84, 5],
  [115, 112, 6],
  [99, 99.5, 2],
  [105, 103, 4],
  [70, 86, 3],
  [130, 100, 4],
  [140, 110, 5],
  [125, 112, 4],
  [118, 116, 6],
  [92, 94, 5],
  [108, 107, 3.5],
  [86, 89, 4.5],
  [150, 121, 2],
  [97, 96, 5.5],
];

export function formatNumber(value, digits = 4) {
  if (!Number.isFinite(value)) return "not a finite number";
  const abs = Math.abs(value);
  if (abs !== 0 && (abs < 0.001 || abs >= 10000)) return value.toExponential(digits);
  return value.toFixed(digits);
}

export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

function positive(name, value) {
  const number = Number(value);
  if (!Number.isFinite(number) || number <= 0) throw new Error(`${name} must be a finite positive number.`);
  return number;
}

export function selfWeight(breadth, depth) {
  return RHO * G * positive("breadth", breadth) * positive("depth", depth);
}

export function lineLoad(breadth, depth, live = LIVE) {
  return positive("live", live) + selfWeight(breadth, depth);
}

export function secondMoment(breadth, depth) {
  return positive("breadth", breadth) * positive("depth", depth) ** 3 / 12;
}

export function peakStressMPa(breadth, depth, live = LIVE) {
  const b = positive("breadth", breadth);
  const d = positive("depth", depth);
  const weight = lineLoad(b, d, live);
  const inertia = secondMoment(b, d);
  const moment = weight * SPAN ** 2 / 8;
  return (moment * (d / 2) / inertia) / 1e6;
}

export function deflectionM(breadth, depth, live = LIVE) {
  const b = positive("breadth", breadth);
  const d = positive("depth", depth);
  const weight = lineLoad(b, d, live);
  return (5 * weight * SPAN ** 4) / (384 * E * secondMoment(b, d));
}

export function carbonKg(breadth, depth) {
  const b = positive("breadth", breadth);
  const d = positive("depth", depth);
  return RHO * b * d * SPAN * FACTOR;
}

export function massKg(breadth, depth) {
  return RHO * positive("breadth", breadth) * positive("depth", depth) * SPAN;
}

export function response(breadth, depth, live = LIVE) {
  const stress = peakStressMPa(breadth, depth, live);
  const sag = deflectionM(breadth, depth, live);
  return {
    stress,
    carbon: carbonKg(breadth, depth),
    deflectionMm: sag * 1000,
    mass: massKg(breadth, depth),
    selfWeight: selfWeight(breadth, depth),
    momentKNm: (lineLoad(breadth, depth, live) * SPAN ** 2 / 8) / 1000,
    stressFeasible: stress <= STRESS_LIMIT,
    deflectionFeasible: sag <= SPAN / 250,
  };
}

export function feasible(breadth, depth, live = LIVE) {
  const item = response(breadth, depth, live);
  return item.stressFeasible && item.deflectionFeasible;
}

function slope(breadth, depth) {
  const b = positive("breadth", breadth);
  const d = positive("depth", depth);
  const specific = RHO * G * b;
  const weight = LIVE + specific * d;
  return (0.75 * SPAN ** 2 / b) * ((specific * d - 2 * weight) / d ** 3) / 1e6;
}

function central(breadth, depth) {
  const step = 1e-4;
  return (peakStressMPa(breadth, depth + step) - peakStressMPa(breadth, depth - step)) / (2 * step);
}

function lcg(state) {
  return (Math.imul(1664525, state) + 1013904223) >>> 0;
}

function unit(state) {
  const next = lcg(state);
  return [next / 4294967296, next];
}

export function monteCarloSeries(seed = 7, samples = 64) {
  let state = seed >>> 0;
  const stresses = [];
  for (let i = 0; i < samples; i += 1) {
    const draw = unit(state);
    state = draw[1];
    const live = 20000 + 40000 * draw[0];
    stresses.push(peakStressMPa(B_REF, D_REF, live));
  }
  return stresses;
}

function monteCarloSummary() {
  const stresses = monteCarloSeries();
  const ordered = [...stresses].sort((a, b) => a - b);
  const index = Math.floor(0.9 * (stresses.length - 1));
  const exceed = stresses.filter((value) => value > STRESS_LIMIT).length;
  return {
    mean: stresses.reduce((sum, value) => sum + value, 0) / stresses.length,
    quantile: ordered[index],
    exceedance: exceed / stresses.length,
  };
}

function kernel(left, right, signal) {
  const diff = (left - right) / GP_LENGTH;
  return signal * Math.exp(-0.5 * diff * diff);
}

function cholesky(matrix) {
  const n = matrix.length;
  const lower = Array.from({ length: n }, () => Array(n).fill(0));
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j <= i; j += 1) {
      let total = matrix[i][j];
      for (let k = 0; k < j; k += 1) total -= lower[i][k] * lower[j][k];
      if (i === j) lower[i][j] = Math.sqrt(total);
      else lower[i][j] = total / lower[j][j];
    }
  }
  return lower;
}

function forward(lower, rhs) {
  const solved = Array(rhs.length).fill(0);
  for (let i = 0; i < rhs.length; i += 1) {
    let total = rhs[i];
    for (let k = 0; k < i; k += 1) total -= lower[i][k] * solved[k];
    solved[i] = total / lower[i][i];
  }
  return solved;
}

function back(lower, rhs) {
  const solved = Array(rhs.length).fill(0);
  for (let i = rhs.length - 1; i >= 0; i -= 1) {
    let total = rhs[i];
    for (let k = i + 1; k < rhs.length; k += 1) total -= lower[k][i] * solved[k];
    solved[i] = total / lower[i][i];
  }
  return solved;
}

export function teachingGp(query) {
  const depths = [0.16, 0.24, 0.32, 0.4, 0.48];
  const stresses = depths.map((depth) => peakStressMPa(B_REF, depth));
  const prior = stresses.reduce((sum, value) => sum + value, 0) / stresses.length;
  const signal = stresses.reduce((sum, value) => sum + (value - prior) ** 2, 0) / stresses.length;
  const n = depths.length;
  const covariance = Array.from({ length: n }, () => Array(n).fill(0));
  for (let i = 0; i < n; i += 1) {
    for (let j = 0; j < n; j += 1) {
      covariance[i][j] = kernel(depths[i], depths[j], signal);
      if (i === j) covariance[i][j] += GP_NOISE;
    }
  }
  const lower = cholesky(covariance);
  const alpha = back(lower, forward(lower, stresses.map((value) => value - prior)));
  const column = depths.map((depth) => kernel(depth, query, signal));
  let mean = prior;
  for (let i = 0; i < n; i += 1) mean += column[i] * alpha[i];
  const solved = back(lower, forward(lower, column));
  let variance = kernel(query, query, signal);
  for (let i = 0; i < n; i += 1) variance -= column[i] * solved[i];
  if (variance < 0 && variance > -1e-8) variance = 0;
  const truth = peakStressMPa(B_REF, query);
  return { mean, std: Math.sqrt(variance), truth, absError: Math.abs(truth - mean) };
}

function r2(truth, predicted) {
  const mean = truth.reduce((sum, value) => sum + value, 0) / truth.length;
  let residual = 0;
  let total = 0;
  for (let i = 0; i < truth.length; i += 1) {
    residual += (truth[i] - predicted[i]) ** 2;
    total += (truth[i] - mean) ** 2;
  }
  if (total === 0) return residual === 0 ? 1 : 0;
  return 1 - residual / total;
}

function sibling() {
  const groups = [];
  const values = [];
  const means = [100, 220, 310, 430];
  means.forEach((centre, group) => {
    for (let within = 0; within < 4; within += 1) {
      groups.push(group);
      values.push(centre + within);
    }
  });
  return { groups, values };
}

function predictGrouped(train, test, groups, values) {
  const buckets = new Map();
  train.forEach((index) => {
    const group = groups[index];
    if (!buckets.has(group)) buckets.set(group, []);
    buckets.get(group).push(values[index]);
  });
  const fallback = train.reduce((sum, index) => sum + values[index], 0) / train.length;
  return test.map((index) => {
    const bucket = buckets.get(groups[index]);
    if (!bucket) return fallback;
    return bucket.reduce((sum, value) => sum + value, 0) / bucket.length;
  });
}

function splitScores() {
  const { groups, values } = sibling();
  const randomTest = [3, 7, 11, 15];
  const randomTrain = [...Array(16).keys()].filter((index) => !randomTest.includes(index));
  const groupedTest = [12, 13, 14, 15];
  const groupedTrain = [...Array(12).keys()];
  return {
    random: r2(randomTest.map((index) => values[index]), predictGrouped(randomTrain, randomTest, groups, values)),
    grouped: r2(groupedTest.map((index) => values[index]), predictGrouped(groupedTrain, groupedTest, groups, values)),
  };
}

function coverageReport() {
  let covered = 0;
  let falseSafe = 0;
  let falseConservative = 0;
  COVERAGE.forEach(([truth, mean, std]) => {
    if (Math.abs(truth - mean) <= KAPPA * std) covered += 1;
    const calledSafe = mean + KAPPA * std <= STRESS_LIMIT;
    const actuallySafe = truth <= STRESS_LIMIT;
    if (calledSafe && !actuallySafe) falseSafe += 1;
    if (!calledSafe && actuallySafe) falseConservative += 1;
  });
  return { coverage: covered / COVERAGE.length, covered, falseSafe, falseConservative };
}

function paretoCount() {
  const points = [];
  [0.08, 0.14, 0.22].forEach((breadth) => {
    [0.18, 0.32, 0.5].forEach((depth) => {
      points.push([carbonKg(breadth, depth), peakStressMPa(breadth, depth)]);
    });
  });
  let count = 0;
  points.forEach(([carbon, stress]) => {
    const dominated = points.some(
      ([otherCarbon, otherStress]) =>
        otherCarbon <= carbon && otherStress <= stress && (otherCarbon < carbon || otherStress < stress),
    );
    if (!dominated) count += 1;
  });
  return count;
}

export function gridPoints() {
  const points = [];
  [0.08, 0.14, 0.22].forEach((breadth) => {
    [0.18, 0.32, 0.5].forEach((depth) => {
      const carbon = carbonKg(breadth, depth);
      const stress = peakStressMPa(breadth, depth);
      points.push({ breadth, depth, carbon, stress, feasible: feasible(breadth, depth) });
    });
  });
  points.forEach((point) => {
    point.dominated = points.some(
      (other) =>
        other !== point &&
        other.carbon <= point.carbon &&
        other.stress <= point.stress &&
        (other.carbon < point.carbon || other.stress < point.stress),
    );
  });
  return points;
}

export function ucb(mean, std, kappa = KAPPA) {
  return mean + kappa * std;
}

export const LIMITS = { stress: STRESS_LIMIT, deflectionMm: 24, bMin: B_MIN, bMax: B_MAX, dMin: D_MIN, dMax: D_MAX, live: LIVE, span: SPAN, factor: FACTOR };

export function snapshot() {
  const base = response(B_REF, D_REF);
  const inside = teachingGp(0.36);
  const outside = teachingGp(0.08);
  const scores = splitScores();
  const bands = coverageReport();
  const draw = monteCarloSummary();
  return {
    stress_MPa: base.stress,
    carbon_kgco2e: base.carbon,
    deflection_mm: base.deflectionMm,
    mass_kg: base.mass,
    self_weight_N_per_m: base.selfWeight,
    moment_kNm: base.momentKNm,
    scaled_b: (B_REF - B_MIN) / (B_MAX - B_MIN),
    scaled_d: (D_REF - D_MIN) / (D_MAX - D_MIN),
    slope_MPa_per_m: slope(B_REF, D_REF),
    finite_difference_MPa_per_m: central(B_REF, D_REF),
    slope_gap_MPa_per_m: Math.abs(slope(B_REF, D_REF) - central(B_REF, D_REF)),
    quadratic_minimizer: 0.4,
    gradient_step_x: 0.1 - 0.2 * (2 * (0.1 - 0.4)),
    line_search_x: 0.3,
    kkt_multiplier: 2,
    factorial_count: 4,
    mc_mean_MPa: draw.mean,
    mc_quantile90_MPa: draw.quantile,
    mc_exceedance: draw.exceedance,
    gp_mean_MPa: inside.mean,
    gp_std_MPa: inside.std,
    gp_abs_error_MPa: inside.absError,
    gp_std_outside_MPa: outside.std,
    random_r2: scores.random,
    grouped_r2: scores.grouped,
    random_test_count: 4,
    grouped_test_count: 4,
    coverage: bands.coverage,
    covered_count: bands.covered,
    false_safe_count: bands.falseSafe,
    false_conservative_count: bands.falseConservative,
    ucb_MPa: ucb(inside.mean, inside.std, KAPPA),
    nondominated_count: paretoCount(),
    dataset_rows: 80,
    teaching_population: 16,
    teaching_generations: 12,
    stress_limit_MPa: STRESS_LIMIT,
    deflection_limit_mm: 24,
  };
}
