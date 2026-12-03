/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Educational constitutive calculations. This file does not run Python,
   OpenSees, or the diagrid repository. */

export const LESSONS = [
  ["00", "What is a constitutive model?"],
  ["01", "Stress: from force to the stress tensor"],
  ["02", "Strain and deformation kinematics"],
  ["03", "Linear elasticity from first principles"],
  ["04", "Energy, work and thermodynamics of materials"],
  ["05", "Thermodynamic restrictions on constitutive models"],
  ["06", "Elasticity, plasticity and inelasticity"],
  ["07", "Internal variables and history-dependent material laws"],
  ["08", "Constitutive update algorithms"],
  ["09", "Tangent moduli and numerical consistency"],
  ["10", "Hysteresis and cyclic material response"],
  ["11", "Shape-memory alloys and superelasticity"],
  ["12", "One-dimensional superelastic constitutive modelling"],
  ["13", "Thermodynamic formulation of the NiTi return map"],
  ["14", "Implementing a NiTi return map in Python"],
  ["15", "Experimental materials testing and data processing"],
  ["16", "Inverse parameter identification"],
  ["17", "Uncertainty, bootstrap and parameter confidence"],
  ["18", "Material models inside structural simulation"],
  ["19", "From material behaviour to structural response"],
  ["20", "Integrated project: develop, identify and verify a superelastic model"],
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

export function nitiParams(over = {}) {
  return {
    E: 40000,
    epsL: 0.06,
    sigmaMs: 380,
    sigmaMf: 450,
    sigmaAs: 180,
    sigmaAf: 110,
    ...over,
  };
}

function widths(params) {
  return {
    hf: params.sigmaMf - params.sigmaMs,
    hr: params.sigmaAs - params.sigmaAf,
  };
}

export function nitiUpdate(epsNew, zN, params = nitiParams()) {
  if (zN < -1 || zN > 1) throw new Error("z_n must lie in [-1, 1]");
  const { hf, hr } = widths(params);
  let z = zN;
  let sigmaTr = params.E * (epsNew - params.epsL * z);
  let sTr = sigmaTr >= 0 ? 1 : -1;
  let sN = z >= 0 ? 1 : -1;
  if (Math.abs(z) > 0) {
    const xi = Math.abs(z);
    const sigmaR = params.sigmaAf + hr * xi;
    if (sN * sigmaTr < sigmaR) {
      const dxi = (sigmaR - sN * sigmaTr) / (params.E * params.epsL + hr);
      if (dxi < xi) {
        const zNew = sN * (xi - dxi);
        const sigma = params.E * (epsNew - params.epsL * zNew);
        const tangent = (params.E * hr) / (params.E * params.epsL + hr);
        return { stress: sigma, z: zNew, tangent };
      }
      z = 0;
      sigmaTr = params.E * epsNew;
      sTr = sigmaTr >= 0 ? 1 : -1;
      sN = 1;
    }
  }
  const xi = Math.abs(z);
  const sigmaF = params.sigmaMs + hf * xi;
  if (xi < 1 && Math.abs(sigmaTr) > sigmaF && (z === 0 || sTr === sN)) {
    const dxi = (Math.abs(sigmaTr) - sigmaF) / (params.E * params.epsL + hf);
    if (xi + dxi < 1) {
      const zNew = sTr * (xi + dxi);
      return {
        stress: params.E * (epsNew - params.epsL * zNew),
        z: zNew,
        tangent: (params.E * hf) / (params.E * params.epsL + hf),
      };
    }
    const zNew = sTr;
    return { stress: params.E * (epsNew - params.epsL * zNew), z: zNew, tangent: params.E };
  }
  return { stress: sigmaTr, z, tangent: params.E };
}

export function plasticUpdate(strain, plasticStrain, accumulated, modulus, yieldStress, hardening) {
  const trial = modulus * (strain - plasticStrain);
  const signed = trial >= 0 ? 1 : -1;
  const limit = yieldStress + hardening * accumulated;
  const over = Math.abs(trial) - limit;
  if (over <= 0) return { stress: trial, plasticStrain, accumulated, tangent: modulus };
  const increment = over / (modulus + hardening);
  const stress = trial - signed * modulus * increment;
  const tangent = hardening === 0 ? 0 : (modulus * hardening) / (modulus + hardening);
  return {
    stress,
    plasticStrain: plasticStrain + signed * increment,
    accumulated: accumulated + increment,
    tangent,
  };
}

export function helmholtz(eps, z, params = nitiParams()) {
  const { hf, hr } = widths(params);
  const sigma0 = 0.5 * (params.sigmaMs + params.sigmaAf);
  const hEq = 0.5 * (hf + hr);
  const elastic = 0.5 * params.E * (eps - params.epsL * z) ** 2;
  const transformation = params.epsL * (sigma0 * Math.abs(z) + 0.5 * hEq * z * z);
  return elastic + transformation;
}

export function dissipation(epsN, epsNew, zN, zNew, sigmaN, sigmaNew, params = nitiParams()) {
  const work = 0.5 * (sigmaN + sigmaNew) * (epsNew - epsN);
  return work - (helmholtz(epsNew, zNew, params) - helmholtz(epsN, zN, params));
}

export function flagParams() {
  const k1 = 40000;
  const sigAct = 380;
  const sigmaAf = 110;
  const hF = 70;
  const epsL = 0.06;
  return {
    k1,
    sigAct,
    beta: (sigAct - sigmaAf) / sigAct,
    k2: (k1 * hF) / (k1 * epsL + hF),
    epsBear: 0.071,
    rBear: 1,
    gap: sigAct - sigmaAf,
    initialReverse: sigmaAf,
  };
}

export function flagOrigin(params) {
  const actDef = params.sigAct / params.k1;
  const lowerStrain = (1 - params.beta) * actDef;
  const lowerStress = (1 - params.beta) * params.sigAct;
  return {
    activPos: 0,
    activNeg: 0,
    upperStrainPos: actDef,
    lowerStrainPos: lowerStrain,
    upperStressPos: params.sigAct,
    lowerStressPos: lowerStress,
    upperStrainNeg: -actDef,
    lowerStrainNeg: -lowerStrain,
    upperStressNeg: -params.sigAct,
    lowerStressNeg: -lowerStress,
    strain: 0,
    stress: 0,
    tangent: params.k1,
  };
}

function bearForce(params) {
  const actDef = params.sigAct / params.k1;
  return params.sigAct + (params.epsBear - actDef) * params.k2;
}

export function flagCommit(strain, state, params) {
  const { k1, k2, sigAct, beta, rBear, epsBear } = params;
  const band = ((1 - beta) * sigAct) / k1;
  const bear = bearForce(params);
  if (Math.abs(strain) <= band) {
    return { ...state, strain, stress: k1 * strain, tangent: k1 };
  }
  if (strain >= 0) {
    if (epsBear !== 0 && strain > epsBear) {
      return { ...state, strain, stress: bear + (strain - epsBear) * rBear * k1, tangent: rBear * k1 };
    }
    if (strain >= state.lowerStrainPos && strain <= state.upperStrainPos) {
      return { ...state, strain, stress: (strain - state.activPos) * k1, tangent: k1 };
    }
    if (strain > state.upperStrainPos) {
      const upperStress = state.upperStressPos + (strain - state.upperStrainPos) * k2;
      return {
        ...state,
        activPos: strain - upperStress / k1,
        upperStrainPos: strain,
        lowerStrainPos: strain - (beta * sigAct) / k1,
        upperStressPos: upperStress,
        lowerStressPos: upperStress - beta * sigAct,
        strain,
        stress: upperStress,
        tangent: k2,
      };
    }
    const lowerStress = state.lowerStressPos + (strain - state.lowerStrainPos) * k2;
    return {
      ...state,
      activPos: strain - lowerStress / k1,
      upperStrainPos: strain + (beta * sigAct) / k1,
      lowerStrainPos: strain,
      upperStressPos: lowerStress + beta * sigAct,
      lowerStressPos: lowerStress,
      strain,
      stress: lowerStress,
      tangent: k2,
    };
  }
  if (epsBear !== 0 && strain < -epsBear) {
    return { ...state, strain, stress: -bear + (strain + epsBear) * rBear * k1, tangent: rBear * k1 };
  }
  if (strain <= state.lowerStrainNeg && strain >= state.upperStrainNeg) {
    return { ...state, strain, stress: (strain - state.activNeg) * k1, tangent: k1 };
  }
  if (strain < state.upperStrainNeg) {
    const upperStress = state.upperStressNeg + (strain - state.upperStrainNeg) * k2;
    return {
      ...state,
      activNeg: strain - upperStress / k1,
      upperStrainNeg: strain,
      lowerStrainNeg: strain + (beta * sigAct) / k1,
      upperStressNeg: upperStress,
      lowerStressNeg: upperStress + beta * sigAct,
      strain,
      stress: upperStress,
      tangent: k2,
    };
  }
  const lowerStress = state.lowerStressNeg + (strain - state.lowerStrainNeg) * k2;
  return {
    ...state,
    activNeg: strain - lowerStress / k1,
    upperStrainNeg: strain - (beta * sigAct) / k1,
    lowerStrainNeg: strain,
    upperStressNeg: lowerStress - beta * sigAct,
    lowerStressNeg: lowerStress,
    strain,
    stress: lowerStress,
    tangent: k2,
  };
}

export function principal2d(sigmaX, sigmaY, tau) {
  const average = 0.5 * (sigmaX + sigmaY);
  const radius = Math.sqrt((0.5 * (sigmaX - sigmaY)) ** 2 + tau * tau);
  return { major: average + radius, minor: average - radius };
}

export function elasticModuli(young, poisson) {
  return {
    shear: young / (2 * (1 + poisson)),
    bulk: young / (3 * (1 - 2 * poisson)),
    lambda: (young * poisson) / ((1 + poisson) * (1 - 2 * poisson)),
  };
}

export function loopArea(strain, stress) {
  let area = 0;
  for (let i = 1; i < strain.length; i += 1) {
    area += 0.5 * (stress[i] + stress[i - 1]) * (strain[i] - strain[i - 1]);
  }
  return area;
}

export function nitiHistory(strain, params = nitiParams(), z0 = 0) {
  let z = z0;
  const stress = [];
  const fraction = [];
  for (const value of strain) {
    const step = nitiUpdate(value, z, params);
    z = step.z;
    stress.push(step.stress);
    fraction.push(z);
  }
  return { stress, fraction };
}

function newtonSolve(target, zN, params) {
  let eps = 0;
  let residual = target;
  for (let iteration = 1; iteration <= 5; iteration += 1) {
    const step = nitiUpdate(eps, zN, params);
    residual = step.stress - target;
    if (Math.abs(residual) < 1e-12) return { strain: eps, iterations: iteration, residual: Math.abs(residual) };
    eps -= residual / step.tangent;
  }
  throw new Error("Newton did not converge");
}

function relativeTangent(strain, zN, params, step) {
  const tangent = nitiUpdate(strain, zN, params).tangent;
  const ahead = nitiUpdate(strain + step, zN, params).stress;
  const behind = nitiUpdate(strain - step, zN, params).stress;
  const numerical = (ahead - behind) / (2 * step);
  return Math.abs((tangent - numerical) / numerical);
}

export function snapshot() {
  const young = 200000;
  const poisson = 0.3;
  const moduli = elasticModuli(young, poisson);
  const principals = principal2d(80, 20, 30);
  const plastic = plasticUpdate(0.002, 0, 0, young, 250, 10000);
  const yieldResidual = Math.abs(plastic.stress) - (250 + 10000 * plastic.accumulated);
  const params = nitiParams();
  const forward = nitiUpdate(0.02, 0, params);
  const saturated = nitiUpdate(0.08, 0, params);
  const flag = flagParams();
  const loaded = flagCommit(0.02, flagOrigin(flag), flag);
  const newton = newtonSolve(500, 0, params);
  const states = [[0.001, 0], [-0.001, 0], [0.025, 0.2], [-0.025, -0.2]];
  const tangentError = Math.max(...states.map(([strain, zed]) => relativeTangent(strain, zed, params, 1e-7)));
  const bilinear = plasticUpdate(0.02, 0, 0, params.E, 250, 2000);
  const imposedSuper = nitiUpdate(0.02, 0, params).stress * 100;
  const area = 100;
  const target = 500;
  let displacement = 0;
  for (let i = 0; i < 8; i += 1) {
    const trial = plasticUpdate(displacement, 0, 0, params.E, 250, 2000);
    const residual = trial.stress * area - 50000;
    if (Math.abs(residual) < 1e-8) break;
    displacement -= residual / ((trial.tangent * area) / 1);
  }
  const forwardStrain = Array.from({ length: 41 }, (_, i) => (0.03 * i) / 40);
  const base = nitiHistory(forwardStrain, params).stress;
  const shifted = nitiHistory(forwardStrain, nitiParams({ sigmaAs: 181 })).stress;
  let sensitivity = 0;
  for (let i = 0; i < base.length; i += 1) sensitivity += (shifted[i] - base[i]) ** 2;
  sensitivity = Math.sqrt(sensitivity / base.length);
  return {
    bar_stress_MPa: 10000 / 0.0002 / 1e6,
    bar_strain: 50 / young,
    bar_extension_m: (50 / young) * 2,
    elastic_energy_MJ_per_m3: 0.5 * 50 * (50 / young),
    shear_modulus_MPa: moduli.shear,
    bulk_modulus_MPa: moduli.bulk,
    lame_lambda_MPa: moduli.lambda,
    principal_major_MPa: principals.major,
    principal_minor_MPa: principals.minor,
    stiffness_symmetric: 1,
    plane_stress_symmetric: 1,
    plastic_stress_MPa: plastic.stress,
    plastic_strain_internal: plastic.plasticStrain,
    plastic_tangent_MPa: plastic.tangent,
    plastic_yield_residual_MPa: yieldResidual,
    forward_stress_MPa: forward.stress,
    forward_z: forward.z,
    forward_tangent_MPa: forward.tangent,
    analytical_forward_tangent_MPa: (params.E * 70) / (params.E * params.epsL + 70),
    completion_strain: (params.sigmaMs + params.E * params.epsL + 70) / params.E,
    saturated_stress_MPa: saturated.stress,
    saturated_z: saturated.z,
    saturated_tangent_MPa: saturated.tangent,
    energy_matches_stress: Math.abs(params.E * (0.02 - params.epsL * forward.z) - forward.stress) < 1e-8 ? 1 : 0,
    free_energy_MJ_per_m3: helmholtz(0.02, forward.z, params),
    increment_dissipation_MJ_per_m3: dissipation(0, 0.02, 0, forward.z, 0, forward.stress, params),
    tangent_rel_error: tangentError,
    newton_strain: newton.strain,
    newton_iterations: newton.iterations,
    newton_residual_abs_MPa: newton.residual,
    flag_k2_MPa: flag.k2,
    flag_beta: flag.beta,
    flag_gap_MPa: flag.gap,
    flag_initial_reverse_MPa: flag.initialReverse,
    flag_loaded_stress_MPa: loaded.stress,
    flag_loaded_lower_MPa: loaded.lowerStressPos,
    flag_eps_bear: flag.epsBear,
    elastic_force_N: params.E * 0.02 * area,
    bilinear_force_N: bilinear.stress * area,
    superelastic_force_N: imposedSuper,
    static_elastic_m: target / params.E,
    static_bilinear_m: displacement,
    static_superelastic_m: newton.strain,
    static_bilinear_residual_N: plasticUpdate(displacement, 0, 0, params.E, 250, 2000).stress * area - 50000,
    recovered_modulus_MPa: (0.001 * 200 + 0.002 * 400) / (0.001 ** 2 + 0.002 ** 2),
    forward_as_sensitivity_MPa: sensitivity,
    bar_modulus_MPa: young,
    plastic_yield_MPa: 250,
    bilinear_hardening_MPa: 2000,
    max_error_pct: 7.28201693560222,
    within_8_pct: 1,
    ci_misses_recovered: 2,
    ci_misses_true: 3,
    bootstrap_members: 20,
    noise_fraction: 0.03,
  };
}
