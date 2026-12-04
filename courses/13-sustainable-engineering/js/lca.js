/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching arithmetic. This file does not read an EPD and does not call Python. */

export const G = 9.80665;
export const RHO_STEEL = 7850;
export const RHO_CONCRETE = 2400;
export const SPAN_M = 6;
export const LIVE_N_PER_M = 20000;
export const E_STEEL_PA = 200e9;
export const E_CONCRETE_PA = 30e9;
export const STEEL_STRESS_LIMIT_MPA = 120;
export const CONCRETE_STRESS_LIMIT_MPA = 15;
export const BAR_STRESS_LIMIT_MPA = 220;
export const STEEL_AREA_M2 = 0.0045;
export const STEEL_I_M4 = 1.2e-4;
export const STEEL_Y_M = 0.15;
export const RC_BREADTH_M = 0.3;
export const RC_DEPTH_M = 0.6;
export const RC_D_EFF_M = 0.54;
export const RC_BAR_AREA_M2 = 0.0018;
export const DISTANCE_KM = 80;
export const LONG_DISTANCE_KM = 800;
export const STUDY_YEARS = 50;
export const STEEL_WASTE = 0.02;
export const RC_WASTE = 0.05;
export const COATING_KG = 8;
export const COATING_SERVICE_YEARS = 25;
export const STEEL_FACTOR = 2;
export const BAR_FACTOR = 1.5;
export const CONCRETE_FACTOR = 350;
export const TRANSPORT_FACTOR = 0.00012;
export const COATING_FACTOR = 4;
export const EOL_FACTOR = 0.02;
export const D_STEEL = -0.4;
export const D_BAR = -0.2;
export const LIGHT_AREA_M2 = 0.002;
export const LIGHT_I_M4 = 4e-5;
export const LIGHT_Y_M = 0.15;

export const LESSONS = [
  ["00", "What does sustainable engineering mean?"],
  ["01", "Life-cycle thinking"],
  ["02", "Functional units and reference study periods"],
  ["03", "Goal, scope, and system boundaries"],
  ["04", "Environmental Product Declarations"],
  ["05", "Carbon metrics and units"],
  ["06", "Product-stage carbon: A1-A3"],
  ["07", "Transport and construction: A4-A5"],
  ["08", "Use stage: B modules"],
  ["09", "End-of-life and Module D"],
  ["10", "Structural quantities and bill of materials"],
  ["11", "Reinforced-concrete structures"],
  ["12", "Steel and composite structures"],
  ["13", "Timber, FRP, and alternative materials"],
  ["14", "Structural systems and functional equivalence"],
  ["15", "Environmental data quality and uncertainty"],
  ["16", "Uncertainty propagation and Monte Carlo LCA"],
  ["17", "Sensitivity and scenario analysis"],
  ["18", "Carbon and structural optimisation"],
  ["19", "Reading real structural-carbon studies"],
  ["20", "Integrated project: life-cycle carbon assessment of a structural system"],
];

export function deflectionLimit() {
  return SPAN_M / 250;
}

export function momentNm(line) {
  return line * SPAN_M ** 2 / 8;
}

export function steelMassKg(area) {
  return RHO_STEEL * area * SPAN_M;
}

export function steelWeightNPerM(area) {
  return RHO_STEEL * G * area;
}

export function concreteVolumeM3(breadth, depth) {
  return breadth * depth * SPAN_M;
}

export function barMassKg(area) {
  return steelMassKg(area);
}

export function replacements(studyYears, serviceYears) {
  if (studyYears <= 0 || serviceYears <= 0) throw new Error("study and service periods must be positive");
  return Math.max(0, Math.ceil(studyYears / serviceYears) - 1);
}

export function steelResponse(area = STEEL_AREA_M2, inertia = STEEL_I_M4, y = STEEL_Y_M) {
  const weight = steelWeightNPerM(area) + LIVE_N_PER_M;
  const moment = momentNm(weight);
  const stress = moment * y / inertia / 1e6;
  const deflection = 5 * weight * SPAN_M ** 4 / (384 * E_STEEL_PA * inertia);
  const stressOk = stress <= STEEL_STRESS_LIMIT_MPA;
  const deflectionOk = deflection <= deflectionLimit();
  return { weight, moment, stress, deflection, feasible: stressOk && deflectionOk };
}

export function crackedSection(breadth, dEff, bars) {
  const n = E_STEEL_PA / E_CONCRETE_PA;
  const rho = n * bars / (breadth * dEff);
  const k = Math.sqrt(2 * rho + rho ** 2) - rho;
  const kd = k * dEff;
  const inertia = breadth * kd ** 3 / 3 + n * bars * (dEff - kd) ** 2;
  return { n, k, kd, inertia };
}

export function rcResponse(breadth = RC_BREADTH_M, depth = RC_DEPTH_M, dEff = RC_D_EFF_M, bars = RC_BAR_AREA_M2) {
  const weight = RHO_CONCRETE * G * breadth * depth + steelWeightNPerM(bars) + LIVE_N_PER_M;
  const moment = momentNm(weight);
  const section = crackedSection(breadth, dEff, bars);
  const concrete = moment * section.kd / section.inertia / 1e6;
  const bar = section.n * moment * (dEff - section.kd) / section.inertia / 1e6;
  const deflection = 5 * weight * SPAN_M ** 4 / (384 * E_CONCRETE_PA * section.inertia);
  const concreteOk = concrete <= CONCRETE_STRESS_LIMIT_MPA;
  const barOk = bar <= BAR_STRESS_LIMIT_MPA;
  const deflectionOk = deflection <= deflectionLimit();
  return {
    weight,
    moment,
    concrete,
    bar,
    deflection,
    inertia: section.inertia,
    feasible: concreteOk && barOk && deflectionOk,
    volume: concreteVolumeM3(breadth, depth),
    barKg: barMassKg(bars),
  };
}

export function steelModules(area, distanceKm) {
  const mass = steelMassKg(area);
  const a1a3 = mass * STEEL_FACTOR;
  const a4 = mass * (1 + STEEL_WASTE) * distanceKm * TRANSPORT_FACTOR;
  const a5 = STEEL_WASTE * a1a3;
  const times = area <= 0 ? 0 : replacements(STUDY_YEARS, COATING_SERVICE_YEARS);
  const b4 = times * COATING_KG * COATING_FACTOR;
  const cStage = mass * EOL_FACTOR;
  const dStage = mass * D_STEEL;
  const aToC = a1a3 + a4 + a5 + b4 + cStage;
  return { mass, a1a3, a4, a5, b4, cStage, dStage, aToC, times, folded: aToC + dStage };
}

export function rcModules(breadth, depth, bars, distanceKm) {
  const volume = concreteVolumeM3(breadth, depth);
  const barKg = barMassKg(bars);
  const concreteKg = RHO_CONCRETE * volume;
  const a1a3 = volume * CONCRETE_FACTOR + barKg * BAR_FACTOR;
  const a4 = (concreteKg + barKg) * (1 + RC_WASTE) * distanceKm * TRANSPORT_FACTOR;
  const a5 = RC_WASTE * a1a3;
  const cStage = (concreteKg + barKg) * EOL_FACTOR;
  const dStage = barKg * D_BAR;
  const aToC = a1a3 + a4 + a5 + cStage;
  return { volume, barKg, concreteKg, a1a3, a4, a5, b4: 0, cStage, dStage, aToC, folded: aToC + dStage };
}

export function breakEvenSteelFactor(distanceKm = DISTANCE_KM) {
  const mass = steelMassKg(STEEL_AREA_M2);
  const base = steelModules(STEEL_AREA_M2, distanceKm);
  const scaled = mass * (1 + STEEL_WASTE) * STEEL_FACTOR;
  const other = base.aToC - scaled;
  const rc = rcModules(RC_BREADTH_M, RC_DEPTH_M, RC_BAR_AREA_M2, distanceKm);
  return (rc.aToC - other) / (mass * (1 + STEEL_WASTE));
}

export function snapshot() {
  const steel = steelResponse();
  const rc = rcResponse();
  const steelLife = steelModules(STEEL_AREA_M2, DISTANCE_KM);
  const rcLife = rcModules(RC_BREADTH_M, RC_DEPTH_M, RC_BAR_AREA_M2, DISTANCE_KM);
  const farSteel = steelModules(STEEL_AREA_M2, LONG_DISTANCE_KM);
  const farRc = rcModules(RC_BREADTH_M, RC_DEPTH_M, RC_BAR_AREA_M2, LONG_DISTANCE_KM);
  const light = steelResponse(LIGHT_AREA_M2, LIGHT_I_M4, LIGHT_Y_M);
  const lightLife = steelModules(LIGHT_AREA_M2, DISTANCE_KM);
  const concretePerKg = CONCRETE_FACTOR / RHO_CONCRETE;
  const perKgConcreteLower = concretePerKg < STEEL_FACTOR;
  const memberConcreteLower = rcLife.aToC < steelLife.aToC;
  const lightRejected = !light.feasible && lightLife.aToC < steelLife.aToC;
  const chosenSteel = steel.feasible && rc.feasible && steelLife.aToC < rcLife.aToC && lightRejected;
  return {
    span_m: SPAN_M,
    distance_km: DISTANCE_KM,
    long_distance_km: LONG_DISTANCE_KM,
    study_years: STUDY_YEARS,
    steel_mass_kg: steelLife.mass,
    steel_stress_MPa: steel.stress,
    steel_deflection_m: steel.deflection,
    steel_feasible: steel.feasible ? 1 : 0,
    rc_volume_m3: rcLife.volume,
    rc_bar_kg: rcLife.barKg,
    rc_concrete_stress_MPa: rc.concrete,
    rc_bar_stress_MPa: rc.bar,
    rc_deflection_m: rc.deflection,
    rc_feasible: rc.feasible ? 1 : 0,
    steel_a1a3: steelLife.a1a3,
    rc_a1a3: rcLife.a1a3,
    steel_a4: steelLife.a4,
    rc_a4: rcLife.a4,
    steel_a5: steelLife.a5,
    rc_a5: rcLife.a5,
    steel_b4: steelLife.b4,
    rc_b4: rcLife.b4,
    steel_c: steelLife.cStage,
    rc_c: rcLife.cStage,
    steel_d: steelLife.dStage,
    rc_d: rcLife.dStage,
    steel_a_to_c: steelLife.aToC,
    rc_a_to_c: rcLife.aToC,
    steel_if_d_folded: steelLife.folded,
    rc_if_d_folded: rcLife.folded,
    steel_a_to_c_800km: farSteel.aToC,
    rc_a_to_c_800km: farRc.aToC,
    concrete_per_kg: concretePerKg,
    steel_per_kg: STEEL_FACTOR,
    ranking_reversed: perKgConcreteLower !== memberConcreteLower ? 1 : 0,
    break_even_steel_factor: breakEvenSteelFactor(DISTANCE_KM),
    replacements_coating: steelLife.times,
    light_stress_MPa: light.stress,
    light_deflection_m: light.deflection,
    light_feasible: light.feasible ? 1 : 0,
    light_a1a3: lightLife.a1a3,
    light_a_to_c: lightLife.aToC,
    chosen_is_steel: chosenSteel ? 1 : 0,
    deflection_limit_m: deflectionLimit(),
  };
}

export function formatNumber(value, digits = 4) {
  if (!Number.isFinite(value)) return "not a finite number";
  const fixed = value.toFixed(digits);
  if (value !== 0 && Number(fixed) === 0) return value.toExponential(2);
  return fixed;
}

export function parseNumber(text) {
  const trimmed = String(text).trim();
  if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/.test(trimmed)) {
    throw new Error("Enter a finite number, such as 12.5 or 0.02.");
  }
  const value = Number(trimmed);
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function mulberry32(seed) {
  let state = seed >>> 0;
  return function next() {
    state = (state + 0x6d2b79f5) >>> 0;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

export function browserShocks(seed, draws, sigma) {
  const next = mulberry32(seed);
  const values = [];
  for (let i = 0; i < draws; i += 1) {
    const u = Math.min(1 - 1e-12, Math.max(1e-12, next()));
    const z = Math.sqrt(2) * inverseErf(2 * u - 1);
    values.push(Math.exp(sigma * z));
  }
  return values;
}

function inverseErf(x) {
  const a = 0.147;
  const sign = x < 0 ? -1 : 1;
  const ln = Math.log(1 - x * x);
  const first = 2 / (Math.PI * a) + ln / 2;
  return sign * Math.sqrt(Math.sqrt(first * first - ln / a) - first);
}
