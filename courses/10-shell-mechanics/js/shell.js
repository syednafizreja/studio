/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Educational shell calculations. This file does not run Python or CalculiX.
   Positive force density is tension. That is not the ShellForm sign. */

export const RADIUS_M = 4;
export const SPHERE_RADIUS_M = 4;
export const E_PA = 200e9;
export const NU = 0.3;
export const THICKNESS_M = 0.01;
export const PLATE_SIDE_M = 1;
export const VESSEL_RADIUS_M = 2;
export const VESSEL_THICKNESS_M = 0.01;
export const VESSEL_PRESSURE_PA = 1e5;
export const VESSEL_NU = 0;
export const HALF_SPAN_M = 1;
export const RISE_M = 0.2;
export const EA_N = 1e6;
export const SAMPLES = 4000;
export const IMPERFECT_DROP_M = 0.02;
export const SCORDELIS_TARGET = 0.3024;
export const SCORDELIS_DEEP = 0.3086;
export const CANTILEVER_TIP_M = -0.001;

export const LESSONS = [
  ["00", "What is a structural shell?"],
  ["01", "Geometry of curved surfaces"],
  ["02", "Surface differential geometry"],
  ["03", "Shell geometry and structural behaviour"],
  ["04", "Membrane action in shells"],
  ["05", "Bending action and shell deformation"],
  ["06", "Material and geometric modelling of shells"],
  ["07", "Equilibrium and form-finding"],
  ["08", "Force-density method from first principles"],
  ["09", "Computational form-finding laboratories"],
  ["10", "From form-found geometry to shell models"],
  ["11", "Thin-shell finite element foundations"],
  ["12", "CalculiX shell modelling"],
  ["13", "Linear static shell analysis"],
  ["14", "Linear buckling theory"],
  ["15", "Buckling of shell structures"],
  ["16", "Geometric imperfections and imperfection sensitivity"],
  ["17", "Geometrically nonlinear shell analysis"],
  ["18", "Verification, validation and mesh convergence"],
  ["19", "Integrated research-style shell project"],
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

export function solveLinear(matrix, rhs) {
  const n = rhs.length;
  if (n === 0) return [];
  const m = matrix.map((row, i) => row.map((value) => value).concat([Number(rhs[i])]));
  for (let col = 0; col < n; col += 1) {
    let pivot = col;
    for (let row = col + 1; row < n; row += 1) {
      if (Math.abs(m[row][col]) > Math.abs(m[pivot][col])) pivot = row;
    }
    if (Math.abs(m[pivot][col]) <= 1e-14) throw new Error("singular");
    if (pivot !== col) {
      const saved = m[col];
      m[col] = m[pivot];
      m[pivot] = saved;
    }
    const scale = m[col][col];
    for (let row = col + 1; row < n; row += 1) {
      const factor = m[row][col] / scale;
      if (factor === 0) continue;
      for (let j = col; j < n + 1; j += 1) m[row][j] -= factor * m[col][j];
    }
  }
  const x = new Array(n).fill(0);
  for (let row = n - 1; row >= 0; row -= 1) {
    let total = m[row][n];
    for (let col = row + 1; col < n; col += 1) total -= m[row][col] * x[col];
    x[row] = total / m[row][row];
  }
  return x;
}

export function solveNetwork(coordinates, edges, densities, fixed, loads) {
  const count = coordinates.length;
  const held = new Set(fixed);
  const free = [];
  for (let i = 0; i < count; i += 1) if (!held.has(i)) free.push(i);
  if (free.length === 0) return coordinates.map((row) => row.slice());
  const index = new Map(free.map((node, row) => [node, row]));
  const size = free.length;
  const matrix = Array.from({ length: size }, () => new Array(size).fill(0));
  const incident = Array.from({ length: count }, () => []);
  edges.forEach(([left, right], edge) => {
    const density = densities[edge];
    incident[left].push([right, density]);
    incident[right].push([left, density]);
  });
  for (const node of free) {
    const row = index.get(node);
    for (const [other, density] of incident[node]) {
      matrix[row][row] += density;
      if (index.has(other)) matrix[row][index.get(other)] -= density;
    }
  }
  const solved = coordinates.map((row) => row.slice());
  for (let axis = 0; axis < 3; axis += 1) {
    const rhs = free.map((node) => {
      let value = loads[node][axis];
      for (const [other, density] of incident[node]) {
        if (!index.has(other)) value += density * coordinates[other][axis];
      }
      return value;
    });
    const part = solveLinear(matrix, rhs);
    free.forEach((node, row) => {
      solved[node][axis] = part[row];
    });
  }
  return solved;
}

export function residual(coordinates, edges, densities, fixed, loads) {
  const held = new Set(fixed);
  const incident = Array.from({ length: coordinates.length }, () => []);
  edges.forEach(([left, right], edge) => {
    const density = densities[edge];
    incident[left].push([right, density]);
    incident[right].push([left, density]);
  });
  let worst = 0;
  coordinates.forEach((point, node) => {
    if (held.has(node)) return;
    for (let axis = 0; axis < 3; axis += 1) {
      let total = -loads[node][axis];
      for (const [other, density] of incident[node]) {
        total += density * (point[axis] - coordinates[other][axis]);
      }
      worst = Math.max(worst, Math.abs(total));
    }
  });
  return worst;
}

export function classroomTripod(density = 1, loadZ = -3) {
  const coordinates = [[0, 0, 2], [2, 0, 2], [1, 2, 2], [0, 0, 0]];
  const edges = [[0, 3], [1, 3], [2, 3]];
  const densities = [density, density, density];
  const fixed = [0, 1, 2];
  const loads = [[0, 0, 0], [0, 0, 0], [0, 0, 0], [0, 0, loadZ]];
  const found = solveNetwork(coordinates, edges, densities, fixed, loads);
  return {
    coordinates: found,
    x_m: found[3][0],
    y_m: found[3][1],
    z_m: found[3][2],
    residual_n: residual(found, edges, densities, fixed, loads),
  };
}

export function classroomCable(endDensity = 2, midDensity = 1, loadZ = -1) {
  const coordinates = [[0, 0, 0], [2, 0, 0], [0, 0, 0], [0, 0, 0]];
  const edges = [[0, 2], [2, 3], [3, 1]];
  const densities = [endDensity, midDensity, endDensity];
  const fixed = [0, 1];
  const loads = [[0, 0, 0], [0, 0, 0], [0, 0, loadZ], [0, 0, loadZ]];
  const found = solveNetwork(coordinates, edges, densities, fixed, loads);
  return {
    coordinates: found,
    left_x_m: found[2][0],
    left_z_m: found[2][2],
    right_x_m: found[3][0],
    right_z_m: found[3][2],
    residual_n: residual(found, edges, densities, fixed, loads),
  };
}

export function cylinderPoint(xM, phiRad, radiusM = RADIUS_M) {
  return [xM, radiusM * Math.sin(phiRad), radiusM * Math.cos(phiRad)];
}

export function cylinderNormal(phiRad) {
  return [0, Math.sin(phiRad), Math.cos(phiRad)];
}

export function cylinderFundamental(radiusM = RADIUS_M) {
  const firstG = radiusM * radiusM;
  const secondG = -radiusM;
  return { E: 1, F: 0, G: firstG, g: secondG, kappa_phi_1_per_m: secondG / firstG };
}

export function cylinderCurvature(radiusM = RADIUS_M) {
  const kappa1 = 0;
  const kappa2 = -1 / radiusM;
  return {
    kappa_1_1_per_m: kappa1,
    kappa_2_1_per_m: kappa2,
    gaussian_1_per_m2: kappa1 * kappa2,
    mean_1_per_m: 0.5 * (kappa1 + kappa2),
    magnitude_1_per_m: 1 / radiusM,
  };
}

export function sphereCurvature(radiusM = SPHERE_RADIUS_M) {
  const kappa = -1 / radiusM;
  return {
    kappa_1_per_m: kappa,
    gaussian_1_per_m2: kappa * kappa,
    mean_1_per_m: kappa,
    magnitude_1_per_m: 1 / radiusM,
  };
}

export function edgeZoneM(radiusM, thicknessM) {
  if (radiusM <= 0 || thicknessM <= 0) throw new Error("radius and thickness must be positive");
  return Math.sqrt(radiusM * thicknessM);
}

export function bendingStiffness(ePa = E_PA, thicknessM = THICKNESS_M, nu = NU) {
  return ePa * thicknessM ** 3 / (12 * (1 - nu * nu));
}

export function membraneStiffness(ePa = E_PA, thicknessM = THICKNESS_M, nu = NU) {
  return ePa * thicknessM / (1 - nu * nu);
}

export function cylinderMembrane(pressurePa = VESSEL_PRESSURE_PA, radiusM = VESSEL_RADIUS_M, thicknessM = VESSEL_THICKNESS_M, ePa = E_PA, nu = VESSEL_NU) {
  const nHoop = pressurePa * radiusM;
  const nLong = 0.5 * pressurePa * radiusM;
  const sigmaHoop = nHoop / thicknessM;
  const sigmaLong = nLong / thicknessM;
  const strainHoop = (sigmaHoop - nu * sigmaLong) / ePa;
  return {
    n_hoop_n_per_m: nHoop,
    n_long_n_per_m: nLong,
    sigma_hoop_pa: sigmaHoop,
    sigma_long_pa: sigmaLong,
    radial_m: strainHoop * radiusM,
  };
}

export function plateNcr(ePa = E_PA, thicknessM = THICKNESS_M, nu = NU, sideM = PLATE_SIDE_M) {
  return 4 * Math.PI ** 2 * bendingStiffness(ePa, thicknessM, nu) / (sideM * sideM);
}

export function zoellyPressure(ePa = E_PA, thicknessM = THICKNESS_M, radiusM = VESSEL_RADIUS_M, nu = NU) {
  return 2 * ePa * (thicknessM / radiusM) ** 2 / Math.sqrt(3 * (1 - nu * nu));
}

export function cylinderAxialStress(ePa = E_PA, thicknessM = THICKNESS_M, radiusM = VESSEL_RADIUS_M, nu = NU) {
  return ePa * (thicknessM / radiusM) / Math.sqrt(3 * (1 - nu * nu));
}

export function barLength(heightM, halfSpanM = HALF_SPAN_M) {
  return Math.sqrt(halfSpanM * halfSpanM + heightM * heightM);
}

export function loadAt(dropM, riseM = RISE_M, halfSpanM = HALF_SPAN_M, eaN = EA_N, slackLengthM = null) {
  const height = riseM - dropM;
  const length = barLength(height, halfSpanM);
  const slack = slackLengthM === null ? barLength(riseM, halfSpanM) : slackLengthM;
  const force = eaN * (length - slack) / slack;
  return -2 * force * height / length;
}

export function peakLoad(riseM = RISE_M, slackLengthM = null, samples = SAMPLES) {
  let best = 0;
  let bestDrop = 0;
  for (let step = 1; step < samples; step += 1) {
    const drop = riseM * step / samples;
    const value = loadAt(drop, riseM, HALF_SPAN_M, EA_N, slackLengthM);
    if (value > best) {
      best = value;
      bestDrop = drop;
    }
  }
  return [best, bestDrop];
}

export function newtonStep(dropM, targetN, riseM = RISE_M, slackLengthM = null, stepM = 1e-6) {
  const here = loadAt(dropM, riseM, HALF_SPAN_M, EA_N, slackLengthM);
  const ahead = loadAt(dropM + stepM, riseM, HALF_SPAN_M, EA_N, slackLengthM);
  const behind = loadAt(dropM - stepM, riseM, HALF_SPAN_M, EA_N, slackLengthM);
  const slope = (ahead - behind) / (2 * stepM);
  if (slope === 0) throw new Error("the tangent is flat");
  return dropM - (here - targetN) / slope;
}

export function convergeDrop(targetN, startM = 0.01, rounds = 12) {
  let drop = startM;
  for (let i = 0; i < rounds; i += 1) drop = newtonStep(drop, targetN);
  return drop;
}

export function beamTip(loadN = -10, lengthM = 2, widthM = 0.2, thicknessM = 0.02, youngPa = 2e11) {
  const inertia = widthM * thicknessM ** 3 / 12;
  return loadN * lengthM ** 3 / (3 * youngPa * inertia);
}

export function beamTipTrapezoid(panels, loadN = -10, lengthM = 2, widthM = 0.2, thicknessM = 0.02, youngPa = 2e11) {
  const inertia = widthM * thicknessM ** 3 / 12;
  const ei = youngPa * inertia;
  const h = lengthM / panels;
  const moment = (x) => loadN * (lengthM - x);
  const slope = [0];
  for (let i = 0; i < panels; i += 1) {
    const a = moment(i * h) / ei;
    const b = moment((i + 1) * h) / ei;
    slope.push(slope[i] + 0.5 * (a + b) * h);
  }
  let disp = 0;
  for (let i = 0; i < panels; i += 1) disp += 0.5 * (slope[i] + slope[i + 1]) * h;
  return disp;
}

export function gridCounts(nu, nv) {
  return { nodes: (nu + 1) * (nv + 1), elements: nu * nv };
}

export function snapshot() {
  const curve = cylinderCurvature();
  const form = cylinderFundamental();
  const sphere = sphereCurvature();
  const crown = cylinderPoint(0, 0);
  const normal = cylinderNormal(0);
  const vessel = cylinderMembrane();
  const tripod = classroomTripod();
  const cable = classroomCable();
  const [perfect, perfectDrop] = peakLoad();
  const imperfectRise = RISE_M - IMPERFECT_DROP_M;
  const [imperfect, imperfectDrop] = peakLoad(imperfectRise);
  const start = 0.01;
  const first = newtonStep(start, 1000);
  const corrected = convergeDrop(1000, start);
  return {
    cyl_radius_m: RADIUS_M,
    cyl_kappa1_1_per_m: curve.kappa_1_1_per_m,
    cyl_kappa2_1_per_m: curve.kappa_2_1_per_m,
    cyl_gaussian_1_per_m2: curve.gaussian_1_per_m2,
    cyl_mean_1_per_m: curve.mean_1_per_m,
    cyl_kappa_magnitude_1_per_m: curve.magnitude_1_per_m,
    cyl_first_g_m2: form.G,
    cyl_second_g_m: form.g,
    sph_gaussian_1_per_m2: sphere.gaussian_1_per_m2,
    sph_mean_1_per_m: sphere.mean_1_per_m,
    crown_z_m: crown[2],
    crown_normal_z: normal[2],
    edge_zone_m: edgeZoneM(RADIUS_M, THICKNESS_M),
    bending_stiffness_nm: bendingStiffness(),
    membrane_stiffness_n_per_m: membraneStiffness(),
    stiffness_ratio_m2: bendingStiffness() / membraneStiffness(),
    hoop_n_per_m: vessel.n_hoop_n_per_m,
    long_n_per_m: vessel.n_long_n_per_m,
    hoop_stress_pa: vessel.sigma_hoop_pa,
    long_stress_pa: vessel.sigma_long_pa,
    radial_membrane_m: vessel.radial_m,
    plate_ncr_n_per_m: plateNcr(),
    zoelly_pa: zoellyPressure(),
    cylinder_axial_pa: cylinderAxialStress(),
    tripod_x_m: tripod.x_m,
    tripod_y_m: tripod.y_m,
    tripod_z_m: tripod.z_m,
    tripod_residual_n: tripod.residual_n,
    cable_x_m: cable.left_x_m,
    cable_z_m: cable.left_z_m,
    cable_residual_n: cable.residual_n,
    arch_peak_n: perfect,
    arch_peak_drop_m: perfectDrop,
    arch_imperfect_peak_n: imperfect,
    arch_imperfect_drop_m: imperfectDrop,
    first_newton_drop_m: first,
    first_newton_load_n: loadAt(first),
    newton_drop_m: corrected,
    newton_load_n: loadAt(corrected),
    cantilever_tip_m: CANTILEVER_TIP_M,
    scordelis_target: SCORDELIS_TARGET,
    scordelis_deep: SCORDELIS_DEEP,
    young_pa: E_PA,
    poisson: NU,
    vessel_radius_m: VESSEL_RADIUS_M,
  };
}
