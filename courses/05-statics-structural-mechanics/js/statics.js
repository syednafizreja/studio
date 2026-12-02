/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching models for Course 05. These functions are JavaScript.
   They do not run Python. A beam drawn here is not a building. */

export const E_PA = 200.0e9;
export const BEAM_L_M = 6.0;
export const BEAM_P_N = 12000.0;
export const BEAM_A_M = 2.0;
export const UDL_W_N_PER_M = 4000.0;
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
export const WIDTH_M = 0.05;
export const DEPTH_M = 0.2;

export const LESSONS = [
  ["00", "How Structures Carry Loads"],
  ["01", "Supports and Boundary Conditions"],
  ["02", "Free-Body Diagrams and Equilibrium"],
  ["03", "Resultants, Couples, and Distributed Loads"],
  ["04", "Plane Trusses and the Method of Joints"],
  ["05", "The Method of Sections"],
  ["06", "Shear and Bending Moment"],
  ["07", "Shear and Moment Diagrams"],
  ["08", "Frames and Multi-Member Systems"],
  ["09", "Axial Force, Stress, and Deformation"],
  ["10", "Centroids and Second Moments of Area"],
  ["11", "Bending Stress"],
  ["12", "Transverse Shear Stress"],
  ["13", "Deflection of Determinate Beams"],
  ["14", "Stability, Determinacy, and Model Limits"],
  ["15", "Integrated Determinate-Structure Project"],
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
