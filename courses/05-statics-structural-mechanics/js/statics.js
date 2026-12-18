/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching models for Course 05. These functions are JavaScript.
   They do not run Python. A beam drawn here is not a building. */

import { BENCH, benchDeflectionDownM } from "../../../src/mechanics/bench-beam.js";

export const E_PA = BENCH.modulus_Pa;
export const BEAM_L_M = BENCH.length_m;
export const BEAM_P_N = 12000.0;
export const BEAM_A_M = 2.0;
export const UDL_W_N_PER_M = BENCH.intensity_N_per_m;
export const TRUSS_SPAN_M = 6.0;
export const TRUSS_HEIGHT_M = 4.0;
export const TRUSS_P_N = 12000.0;
export const BOOM_M = 2.0;
export const RISE_M = 1.5;
export const TIE_M = 2.5;
export const BRACKET_P_N = 12000.0;
export const BAR_L_M = 2.0;
export const BAR_A_M2 = 500.0e-6;
export const BAR_N_N = 40000.0;
export const WIDTH_M = BENCH.width_m;
export const DEPTH_M = BENCH.depth_m;
export const NU = 0.3;
export const ALPHA_PER_K = 12.0e-6;
export const DELTA_T_K = 40.0;
export const SHAFT_D_M = 0.04;
export const SHAFT_L_M = 1.0;
export const SHAFT_T_NM = 200.0;
export const COLUMN_D_M = 0.02;
export const COLUMN_L_M = 2.0;
export const CANTILEVER_L_M = 2.0;
export const CANTILEVER_P_N = 12000.0;
export const COMBINED_AXIAL_N = 20000.0;
export const TRUSS_AREA_M2 = 500.0e-6;
export const PAIR_DOWN_N = 10000.0;
export const PAIR_UP_N = 10000.0;
export const PAIR_DOWN_M = 2.0;
export const PAIR_UP_M = 4.0;

export const LESSONS = [
  ["00", "How Structures Carry Loads"],
  ["01", "Supports and Boundary Conditions"],
  ["02", "Free-Body Diagrams and Equilibrium"],
  ["03", "Truss Mechanics"],
  ["04", "Method of Sections and Zero-Force Members"],
  ["05", "Beam Equilibrium and Internal Forces"],
  ["06", "Shear Force and Bending Moment Diagrams"],
  ["07", "Axial Stress and Strain"],
  ["08", "Shear Stress and Torsion"],
  ["09", "Section Properties and Bending Stress"],
  ["10", "Beam Deflection and Elastic Curves"],
  ["11", "Energy Methods and Virtual Work"],
  ["12", "Combined Stress and Structural Behaviour"],
  ["13", "Determinate Frames and Structural Stability"],
  ["14", "Computational Structural Mechanics Foundations"],
  ["15", "Integrated Structural Mechanics Project"],
];

export function beamReactions(loadN = BEAM_P_N, spanM = BEAM_L_M, placeM = BEAM_A_M) {
  if (spanM <= 0) throw new Error("The span must be positive.");
  if (placeM < 0 || placeM > spanM) throw new Error("The load must lie on the span.");
  const right = (loadN * placeM) / spanM;
  const left = loadN - right;
  return [left, right];
}

export function shearPointN(xM, side = "left", loadN = BEAM_P_N, spanM = BEAM_L_M, placeM = BEAM_A_M) {
  if (xM < 0 || xM > spanM) throw new Error("x is outside the span.");
  const [left] = beamReactions(loadN, spanM, placeM);
  if (xM < placeM || (xM === placeM && side === "left")) return left;
  if (xM > placeM || (xM === placeM && side === "right")) return left - loadN;
  throw new Error("At the point load, side must be left or right.");
}

export function momentPointNm(xM, loadN = BEAM_P_N, spanM = BEAM_L_M, placeM = BEAM_A_M) {
  if (xM < 0 || xM > spanM) throw new Error("x is outside the span.");
  const [left] = beamReactions(loadN, spanM, placeM);
  let moment = left * xM;
  if (xM > placeM) moment -= loadN * (xM - placeM);
  return moment;
}

export function udlReactions(intensity = UDL_W_N_PER_M, spanM = BEAM_L_M) {
  if (spanM <= 0 || intensity < 0) throw new Error("The span must be positive and the intensity must not be negative.");
  const each = (intensity * spanM) / 2;
  return [each, each];
}

export function shearUdlN(xM, intensity = UDL_W_N_PER_M, spanM = BEAM_L_M) {
  if (xM < 0 || xM > spanM) throw new Error("x is outside the span.");
  const [left] = udlReactions(intensity, spanM);
  return left - intensity * xM;
}

export function udlDeflectionDownM(xM, intensity = UDL_W_N_PER_M, spanM = BEAM_L_M) {
  return benchDeflectionDownM(xM, intensity, spanM);
}

export function momentUdlNm(xM, intensity = UDL_W_N_PER_M, spanM = BEAM_L_M) {
  if (xM < 0 || xM > spanM) throw new Error("x is outside the span.");
  const [left] = udlReactions(intensity, spanM);
  return left * xM - (intensity * xM * xM) / 2;
}

export function truss() {
  const half = TRUSS_SPAN_M / 2;
  const length = Math.sqrt(half * half + TRUSS_HEIGHT_M * TRUSS_HEIGHT_M);
  const sine = TRUSS_HEIGHT_M / length;
  const cosine = half / length;
  const left = TRUSS_P_N / 2;
  const rafter = -TRUSS_P_N / (2 * sine);
  const chord = -rafter * cosine;
  return { axN: 0, ayN: left, byN: left, rafterN: rafter, chordN: chord, lengthM: length, sine, cosine };
}

export function bracket() {
  const sine = RISE_M / TIE_M;
  const cosine = BOOM_M / TIE_M;
  const tie = BRACKET_P_N / sine;
  const boom = -tie * cosine;
  return {
    tieN: tie,
    boomN: boom,
    axN: -boom,
    ayN: 0,
    cxN: -tie * cosine,
    cyN: tie * sine,
    sine,
    cosine,
  };
}

export function axialBar(forceN = BAR_N_N, areaM2 = BAR_A_M2, lengthM = BAR_L_M, modulusPa = E_PA) {
  if (areaM2 <= 0 || lengthM <= 0 || modulusPa <= 0) throw new Error("Area, length, and modulus must be positive.");
  const stress = forceN / areaM2;
  const strain = stress / modulusPa;
  return { stressPa: stress, strain, extensionM: strain * lengthM };
}

export function secondMomentM4(widthM = WIDTH_M, depthM = DEPTH_M) {
  if (widthM <= 0 || depthM <= 0) throw new Error("Width and depth must be positive.");
  return (widthM * depthM ** 3) / 12;
}

export function sectionAreaM2(widthM = WIDTH_M, depthM = DEPTH_M) {
  return widthM * depthM;
}

export function bendingStressPa(momentNm, yM, widthM = WIDTH_M, depthM = DEPTH_M) {
  return (-momentNm * yM) / secondMomentM4(widthM, depthM);
}

export function shearStressRectanglePa(shearN, widthM = WIDTH_M, depthM = DEPTH_M) {
  return (1.5 * shearN) / sectionAreaM2(widthM, depthM);
}

export function firstMomentAtCentroidM3(widthM = WIDTH_M, depthM = DEPTH_M) {
  return (widthM * depthM) / 2 * (depthM / 4);
}

export function deflectionDownM(xM, loadN = BEAM_P_N, spanM = BEAM_L_M, placeM = BEAM_A_M, modulusPa = E_PA) {
  if (xM < 0 || xM > spanM) throw new Error("x is outside the span.");
  const flexural = modulusPa * secondMomentM4();
  const [left] = beamReactions(loadN, spanM, placeM);
  const c3 = (left * spanM ** 3 / 6 - (loadN * (spanM - placeM) ** 3) / 6) / spanM;
  const c1 = c3;
  const elastic = xM <= placeM
    ? -(left * xM ** 3) / 6 + c1 * xM
    : -(left * xM ** 3) / 6 + (loadN * (xM - placeM) ** 3) / 6 + c3 * xM;
  return elastic / flexural;
}

export function shearModulusPa(modulusPa = E_PA, nu = NU) {
  if (nu <= -1 || nu >= 0.5) throw new Error("This isotropic formula needs Poisson's ratio between -1 and 1/2.");
  return modulusPa / (2 * (1 + nu));
}

export function circularSecondMomentM4(diameterM) {
  if (diameterM <= 0) throw new Error("The diameter must be positive.");
  return Math.PI * diameterM ** 4 / 64;
}

export function polarSecondMomentM4(diameterM) {
  if (diameterM <= 0) throw new Error("The diameter must be positive.");
  return Math.PI * diameterM ** 4 / 32;
}

export function torsionShearPa(torqueNm = SHAFT_T_NM, diameterM = SHAFT_D_M) {
  if (torqueNm < 0) throw new Error("State the torque as a positive magnitude.");
  return torqueNm * (diameterM / 2) / polarSecondMomentM4(diameterM);
}

export function twistRad(torqueNm = SHAFT_T_NM, lengthM = SHAFT_L_M, diameterM = SHAFT_D_M, modulusPa = E_PA, nu = NU) {
  if (lengthM <= 0) throw new Error("The length must be positive.");
  return torqueNm * lengthM / (shearModulusPa(modulusPa, nu) * polarSecondMomentM4(diameterM));
}

export function eulerLoadN(lengthM = COLUMN_L_M, diameterM = COLUMN_D_M, modulusPa = E_PA, effectiveFactor = 1) {
  if (lengthM <= 0 || effectiveFactor <= 0) throw new Error("Length and the effective-length factor must be positive.");
  const kl = effectiveFactor * lengthM;
  return Math.PI ** 2 * modulusPa * circularSecondMomentM4(diameterM) / (kl * kl);
}

export function slendernessRatio(lengthM = COLUMN_L_M, diameterM = COLUMN_D_M, effectiveFactor = 1) {
  const area = Math.PI * diameterM ** 2 / 4;
  const radius = Math.sqrt(circularSecondMomentM4(diameterM) / area);
  return effectiveFactor * lengthM / radius;
}

export function lateralStrain(nu = NU) {
  return -nu * axialBar().strain;
}

export function thermalExtensionM(deltaTk = DELTA_T_K, lengthM = BAR_L_M, alphaPerK = ALPHA_PER_K) {
  return alphaPerK * deltaTk * lengthM;
}

export function thermalFixedStressPa(deltaTk = DELTA_T_K, modulusPa = E_PA, alphaPerK = ALPHA_PER_K) {
  return -modulusPa * alphaPerK * deltaTk;
}

export function cantileverTipDownM(loadN = CANTILEVER_P_N, lengthM = CANTILEVER_L_M, modulusPa = E_PA) {
  if (lengthM <= 0) throw new Error("The length must be positive.");
  return loadN * lengthM ** 3 / (3 * modulusPa * secondMomentM4());
}

export function deflectionUpM(xM, loadN = BEAM_P_N, spanM = BEAM_L_M, placeM = BEAM_A_M, modulusPa = E_PA) {
  return -deflectionDownM(xM, loadN, spanM, placeM, modulusPa);
}

export function pairReactions(spanM = BEAM_L_M) {
  if (spanM <= 0) throw new Error("The span must be positive.");
  const right = (PAIR_DOWN_N * PAIR_DOWN_M - PAIR_UP_N * PAIR_UP_M) / spanM;
  const left = PAIR_DOWN_N - PAIR_UP_N - right;
  return [left, right];
}

export function pairMomentNm(xM, spanM = BEAM_L_M) {
  if (xM < 0 || xM > spanM) throw new Error("x is outside the span.");
  const [left] = pairReactions(spanM);
  let moment = left * xM;
  if (xM > PAIR_DOWN_M) moment -= PAIR_DOWN_N * (xM - PAIR_DOWN_M);
  if (xM > PAIR_UP_M) moment += PAIR_UP_N * (xM - PAIR_UP_M);
  return moment;
}

export function contraflexureM() {
  const [left] = pairReactions();
  const denominator = PAIR_DOWN_N - left;
  if (denominator === 0) throw new Error("The moment does not cross zero between the loads.");
  const root = PAIR_DOWN_N * PAIR_DOWN_M / denominator;
  if (root <= PAIR_DOWN_M || root >= PAIR_UP_M) throw new Error("The root is not between the two loads.");
  return root;
}

export function zeroForcePairN(angleRad = Math.PI / 2) {
  const sine = Math.sin(angleRad);
  const cosine = Math.cos(angleRad);
  if (Math.abs(sine) < 1e-12) throw new Error("Collinear members do not determine two forces from this joint alone.");
  const second = 0 / sine;
  const first = -cosine * second;
  return [first, second];
}

export function collinearThirdN(chordN) {
  const third = 0;
  const residualX = chordN - chordN + third * 0;
  const residualY = third;
  if (Math.abs(residualX) > 1e-12 || Math.abs(residualY) > 1e-12) throw new Error("The unloaded joint is not in equilibrium.");
  return third;
}

export function sectionModulusM3(widthM = WIDTH_M, depthM = DEPTH_M) {
  return secondMomentM4(widthM, depthM) / (depthM / 2);
}

export function combinedStressPa(yM, axialN = COMBINED_AXIAL_N, momentNm = momentPointNm(BEAM_A_M)) {
  return axialN / sectionAreaM2() + bendingStressPa(momentNm, yM);
}

export function principalStressPa(normalPa, shearPa) {
  const half = normalPa / 2;
  const radius = Math.sqrt(half * half + shearPa * shearPa);
  return [half + radius, half - radius];
}

export function barStrainEnergyJ(forceN = BAR_N_N, areaM2 = BAR_A_M2, lengthM = BAR_L_M, modulusPa = E_PA) {
  const bar = axialBar(forceN, areaM2, lengthM, modulusPa);
  const fromForce = forceN ** 2 * lengthM / (2 * areaM2 * modulusPa);
  const fromWork = 0.5 * forceN * bar.extensionM;
  if (Math.abs(fromForce - fromWork) > 1e-9) throw new Error("The two strain-energy expressions disagree.");
  return fromWork;
}

export function trussApexDownM(areaM2 = TRUSS_AREA_M2, modulusPa = E_PA) {
  if (areaM2 <= 0) throw new Error("The area must be positive.");
  const forces = truss();
  const nRafter = forces.rafterN / TRUSS_P_N;
  const nChord = forces.chordN / TRUSS_P_N;
  const stiffness = areaM2 * modulusPa;
  return (2 * forces.rafterN * nRafter * forces.lengthM + forces.chordN * nChord * TRUSS_SPAN_M) / stiffness;
}

export function equilibriumResidualBeam() {
  const [left, right] = beamReactions();
  return [left + right - BEAM_P_N, right * BEAM_L_M - BEAM_P_N * BEAM_A_M];
}

export function snapshot() {
  const [leftN, rightN] = beamReactions();
  const forces = truss();
  const wall = bracket();
  const bar = axialBar();
  const inertia = secondMomentM4();
  const momentPeak = momentPointNm(BEAM_A_M);
  const stress = bendingStressPa(momentPeak, DEPTH_M / 2);
  const shear = shearStressRectanglePa(shearPointN(1));
  const [forceResid, momentResid] = equilibriumResidualBeam();
  return {
    reaction_left_kN: leftN / 1000,
    reaction_right_kN: rightN / 1000,
    shear_left_kN: shearPointN(1) / 1000,
    shear_right_kN: shearPointN(3) / 1000,
    moment_peak_kNm: momentPeak / 1000,
    moment_at_4m_kNm: momentPointNm(4) / 1000,
    udl_reaction_kN: udlReactions()[0] / 1000,
    udl_moment_peak_kNm: momentUdlNm(3) / 1000,
    udl_shear_at_3m_kN: shearUdlN(3) / 1000,
    truss_ay_kN: forces.ayN / 1000,
    truss_by_kN: forces.byN / 1000,
    truss_ax_kN: forces.axN / 1000,
    rafter_kN: forces.rafterN / 1000,
    rafter_compression_kN: -forces.rafterN / 1000,
    chord_kN: forces.chordN / 1000,
    tie_kN: wall.tieN / 1000,
    boom_kN: wall.boomN / 1000,
    boom_compression_kN: -wall.boomN / 1000,
    pin_a_horizontal_kN: wall.axN / 1000,
    pin_c_vertical_kN: wall.cyN / 1000,
    bar_stress_MPa: bar.stressPa / 1.0e6,
    bar_extension_mm: bar.extensionM * 1000,
    bar_strain: bar.strain,
    inertia_m4: inertia,
    bending_stress_MPa: -stress / 1.0e6,
    shear_stress_MPa: shear / 1.0e6,
    first_moment_m3: firstMomentAtCentroidM3(),
    deflection_at_load_mm: deflectionDownM(BEAM_A_M) * 1000,
    deflection_at_4m_mm: deflectionDownM(4) * 1000,
    force_residual_N: forceResid,
    moment_residual_Nm: momentResid,
    truss_count_balance: 3 + 3 - 2 * 3,
    beam_indeterminacy_bending: 2,
    beam_indeterminacy_planar: 3,
    roller_beam_shortfall: 1,
    area_m2: sectionAreaM2(),
    lateral_strain: lateralStrain(),
    thermal_extension_mm: thermalExtensionM() * 1000,
    thermal_fixed_stress_MPa: thermalFixedStressPa() / 1.0e6,
    shaft_shear_MPa: torsionShearPa() / 1.0e6,
    shaft_twist_rad: twistRad(),
    polar_m4: polarSecondMomentM4(SHAFT_D_M),
    euler_pinned_kN: eulerLoadN() / 1000,
    euler_free_kN: eulerLoadN(COLUMN_L_M, COLUMN_D_M, E_PA, 2) / 1000,
    slenderness_ratio: slendernessRatio(),
    cantilever_tip_mm: cantileverTipDownM() * 1000,
    deflection_up_at_load_mm: deflectionUpM(BEAM_A_M) * 1000,
    contraflexure_m: contraflexureM(),
    pair_left_kN: pairReactions()[0] / 1000,
    zero_force_kN: zeroForcePairN()[1] / 1000,
    collinear_third_kN: collinearThirdN(truss().chordN) / 1000,
    section_modulus_m3: sectionModulusM3(),
    combined_top_MPa: combinedStressPa(DEPTH_M / 2) / 1.0e6,
    combined_bottom_MPa: combinedStressPa(-DEPTH_M / 2) / 1.0e6,
    principal_max_MPa: principalStressPa(COMBINED_AXIAL_N / sectionAreaM2(), shearStressRectanglePa(shearPointN(1)))[0] / 1.0e6,
    principal_min_MPa: principalStressPa(COMBINED_AXIAL_N / sectionAreaM2(), shearStressRectanglePa(shearPointN(1)))[1] / 1.0e6,
    bar_energy_J: barStrainEnergyJ(),
    truss_apex_mm: trussApexDownM() * 1000,
  };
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
