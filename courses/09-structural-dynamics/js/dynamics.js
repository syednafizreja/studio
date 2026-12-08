/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Educational dynamics. This file does not run Python or OpenSeesPy. */

export const MASS_KG = 1000;
export const STIFFNESS_N_PER_M = 1e6;
export const ZETA = 0.05;
export const FORCE_N = 1000;
export const U0_M = 0.01;
export const YIELD_FORCE_N = 5000;
export const DIAPHRAGM_KA = 1e6;
export const DIAPHRAGM_KB = 2.5e5;
export const DIAPHRAGM_KD = 5e4;
export const DIAPHRAGM_FORCE_N = 1000;
export const PULSE_A = 0.5;
export const PULSE_S = 0.2;
export const SYNTHETIC_DT_S = 0.01;
export const SYNTHETIC_DURATION_S = 10;
export const SYNTHETIC_PERIOD_S = 0.5;
export const SYNTHETIC_CENTRE_S = 3;
export const SYNTHETIC_SIGMA_S = 1.2;
export const SYNTHETIC_PGA = 1;
export const G_M_PER_S2 = 9.80665;

export const LESSONS = [
  ["00", "Why structures vibrate"],
  ["01", "Deriving the equation of motion"],
  ["02", "Undamped free vibration"],
  ["03", "Damped free vibration"],
  ["04", "Harmonic forced vibration and resonance"],
  ["05", "Base excitation and earthquake loading"],
  ["06", "Response spectra from first principles"],
  ["07", "Ground-motion records and seismic input"],
  ["08", "Multi-degree-of-freedom systems"],
  ["09", "Modal analysis and natural modes"],
  ["10", "Modal participation and modal superposition"],
  ["11", "SRSS and CQC modal combination"],
  ["12", "Damping models in structural analysis"],
  ["13", "Numerical integration of dynamic equations"],
  ["14", "Nonlinear dynamic response and hysteresis"],
  ["15", "An SDOF model in OpenSeesPy"],
  ["16", "MDOF frames and modal analysis in OpenSeesPy"],
  ["17", "Ground-motion response-history analysis"],
  ["18", "Diaphragm behaviour and modelling assumptions"],
  ["19", "Nonlinear interpretation and research uncertainty"],
  ["20", "Integrated research-style project"],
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

export function circularFrequency(stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  if (mass <= 0 || stiffness <= 0) throw new Error("Mass and stiffness must be positive.");
  return Math.sqrt(stiffness / mass);
}

export function naturalPeriod(stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  return 2 * Math.PI / circularFrequency(stiffness, mass);
}

export function naturalFrequencyHz(stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  return 1 / naturalPeriod(stiffness, mass);
}

export function criticalDamping(stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  return 2 * Math.sqrt(stiffness * mass);
}

export function dampingCoefficient(zeta = ZETA, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  return zeta * criticalDamping(stiffness, mass);
}

export function dampedFrequency(zeta = ZETA, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  if (zeta >= 1) throw new Error("The damped frequency is defined for underdamped motion.");
  return circularFrequency(stiffness, mass) * Math.sqrt(1 - zeta * zeta);
}

export function logarithmicDecrement(zeta = ZETA) {
  if (zeta <= 0 || zeta >= 1) throw new Error("This decrement is for underdamped motion.");
  return 2 * Math.PI * zeta / Math.sqrt(1 - zeta * zeta);
}

export function undampedFree(time, displacement0 = U0_M, velocity0 = 0, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  const omega = circularFrequency(stiffness, mass);
  return displacement0 * Math.cos(omega * time) + (velocity0 / omega) * Math.sin(omega * time);
}

export function freeResponse(time, zeta, displacement0 = U0_M, velocity0 = 0, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  if (zeta < 0) throw new Error("The damping ratio cannot be negative in this model.");
  const omega = circularFrequency(stiffness, mass);
  if (zeta === 0) return undampedFree(time, displacement0, velocity0, stiffness, mass);
  if (Math.abs(zeta - 1) <= 1e-12) return (displacement0 + (velocity0 + omega * displacement0) * time) * Math.exp(-omega * time);
  if (zeta < 1) {
    const omegaD = omega * Math.sqrt(1 - zeta * zeta);
    const amplitude = displacement0;
    const sine = (velocity0 + zeta * omega * displacement0) / omegaD;
    return Math.exp(-zeta * omega * time) * (amplitude * Math.cos(omegaD * time) + sine * Math.sin(omegaD * time));
  }
  const root = omega * Math.sqrt(zeta * zeta - 1);
  const slow = -zeta * omega + root;
  const fast = -zeta * omega - root;
  const coefficient = (velocity0 - fast * displacement0) / (slow - fast);
  return coefficient * Math.exp(slow * time) + (displacement0 - coefficient) * Math.exp(fast * time);
}

export function frequencyDenominator(ratio, zeta = ZETA) {
  return Math.sqrt((1 - ratio * ratio) ** 2 + (2 * zeta * ratio) ** 2);
}

export function harmonicAmplitude(force = FORCE_N, ratio = 1, zeta = ZETA, stiffness = STIFFNESS_N_PER_M) {
  return (force / stiffness) / frequencyDenominator(ratio, zeta);
}

export function harmonicPhase(ratio = 1, zeta = ZETA) {
  return Math.atan2(2 * zeta * ratio, 1 - ratio * ratio);
}

export function dynamicAmplification(ratio = 1, zeta = ZETA) {
  return 1 / frequencyDenominator(ratio, zeta);
}

export function harmonicTotal(time, force = FORCE_N, ratio = 1, zeta = ZETA, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  const omega = circularFrequency(stiffness, mass);
  const drive = ratio * omega;
  const amplitude = harmonicAmplitude(force, ratio, zeta, stiffness);
  const phase = harmonicPhase(ratio, zeta);
  const cosine = amplitude * Math.cos(phase);
  const sineDrive = amplitude * drive * Math.sin(phase);
  const decayCosine = -cosine;
  const omegaD = omega * Math.sqrt(1 - zeta * zeta);
  const decaySine = (zeta * omega * decayCosine - sineDrive) / omegaD;
  const steady = amplitude * Math.cos(drive * time - phase);
  const decay = Math.exp(-zeta * omega * time);
  return steady + decay * (decayCosine * Math.cos(omegaD * time) + decaySine * Math.sin(omegaD * time));
}

export function mechanicalEnergy(displacement, velocity, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  return 0.5 * mass * velocity * velocity + 0.5 * stiffness * displacement * displacement;
}

export function exactStep(time, force = FORCE_N, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  const omega = circularFrequency(stiffness, mass);
  return (force / stiffness) * (1 - Math.cos(omega * time));
}

export function harmonicBasePeaks(amplitude = 1, zeta = ZETA) {
  return {
    psa_m_per_s2: amplitude / (2 * zeta),
    sa_m_per_s2: amplitude * Math.sqrt(1 + 1 / (4 * zeta * zeta)),
  };
}

export function newmark(mass, stiffness, forceAt, dt, steps, damping = 0, beta = 0.25, gamma = 0.5, displacement = 0, velocity = 0) {
  let acceleration = (forceAt(0) - damping * velocity - stiffness * displacement) / mass;
  const history = [displacement];
  const velocities = [velocity];
  const accelerations = [acceleration];
  for (let step = 1; step <= steps; step += 1) {
    const predicted = displacement + dt * velocity + dt * dt * (0.5 - beta) * acceleration;
    const velocityKnown = velocity + dt * (1 - gamma) * acceleration;
    const denominator = mass + damping * gamma * dt + stiffness * beta * dt * dt;
    acceleration = (forceAt(step * dt) - damping * velocityKnown - stiffness * predicted) / denominator;
    displacement = predicted + beta * dt * dt * acceleration;
    velocity = velocityKnown + dt * gamma * acceleration;
    history.push(displacement);
    velocities.push(velocity);
    accelerations.push(acceleration);
  }
  return { displacement: history, velocity: velocities, acceleration: accelerations, status: 0 };
}

export function centralDifference(mass, stiffness, forceAt, dt, steps, displacement = 0, velocity = 0) {
  let acceleration = (forceAt(0) - stiffness * displacement) / mass;
  let previous = displacement - dt * velocity + 0.5 * dt * dt * acceleration;
  const history = [displacement];
  for (let step = 0; step < steps; step += 1) {
    const updated = 2 * displacement - previous + dt * dt * (forceAt(step * dt) - stiffness * displacement) / mass;
    previous = displacement;
    displacement = updated;
    history.push(displacement);
  }
  return history;
}

export function newmarkStepHistory(steps = 20, mass = MASS_KG, stiffness = STIFFNESS_N_PER_M, force = FORCE_N) {
  const half = naturalPeriod(stiffness, mass) / 2;
  const dt = half / steps;
  const history = newmark(mass, stiffness, () => force, dt, steps);
  return { displacement_m: history.displacement.at(-1), exact_m: exactStep(half, force, stiffness, mass), dt_s: dt, steps };
}

export function halfSine(time, amplitude = PULSE_A, duration = PULSE_S) {
  if (time < 0 || time > duration) return 0;
  return amplitude * Math.sin(Math.PI * time / duration);
}

function rawModulated(time) {
  const envelope = Math.exp(-0.5 * ((time - SYNTHETIC_CENTRE_S) / SYNTHETIC_SIGMA_S) ** 2);
  return Math.sin(2 * Math.PI * time / SYNTHETIC_PERIOD_S) * envelope;
}

export function syntheticSeries(dt = SYNTHETIC_DT_S, duration = SYNTHETIC_DURATION_S, pga = SYNTHETIC_PGA) {
  const count = Math.round(duration / dt) + 1;
  const time = [];
  const raw = [];
  for (let index = 0; index < count; index += 1) {
    const value = index * dt;
    time.push(value);
    raw.push(rawModulated(value));
  }
  const mean = raw.reduce((sum, value) => sum + value, 0) / raw.length;
  const centred = raw.map((value) => value - mean);
  const peak = Math.max(...centred.map((value) => Math.abs(value)));
  const scale = pga / peak;
  const acceleration = centred.map((value) => value * scale);
  const accelerationMean = acceleration.reduce((sum, value) => sum + value, 0) / acceleration.length;
  return {
    time_s: time,
    acceleration_m_per_s2: acceleration,
    dt_s: dt,
    duration_s: time.at(-1),
    samples: count,
    pga_m_per_s2: Math.max(...acceleration.map((value) => Math.abs(value))),
    mean_m_per_s2: accelerationMean,
    scale_after_mean_removal: scale,
    kind: "synthetic",
  };
}

export function cumulativeSquared(series) {
  const values = series.acceleration_m_per_s2;
  let total = 0;
  for (let index = 0; index < values.length - 1; index += 1) {
    total += 0.5 * (values[index] ** 2 + values[index + 1] ** 2) * series.dt_s;
  }
  return total;
}

export function ariasIntensity(series, gravity = G_M_PER_S2) {
  return Math.PI / (2 * gravity) * cumulativeSquared(series);
}

export function significantDuration(series, start = 0.05, stop = 0.95) {
  const values = series.acceleration_m_per_s2;
  const increments = [];
  for (let index = 0; index < values.length - 1; index += 1) {
    increments.push(0.5 * (values[index] ** 2 + values[index + 1] ** 2) * series.dt_s);
  }
  const total = increments.reduce((sum, value) => sum + value, 0);
  let running = 0;
  let begin = null;
  let end = null;
  for (let index = 0; index < increments.length; index += 1) {
    running += increments[index];
    const fraction = running / total;
    if (begin === null && fraction >= start) begin = series.time_s[index + 1];
    if (fraction >= stop) {
      end = series.time_s[index + 1];
      break;
    }
  }
  return { start_s: begin, end_s: end, duration_s: end - begin };
}

export function oscillatorPeaks(acceleration, dt, period, zeta = ZETA) {
  const omega = 2 * Math.PI / period;
  const stiffness = omega * omega;
  const mass = 1;
  const damping = zeta * criticalDamping(stiffness, mass);
  const forceAt = (time) => {
    let index = Math.round(time / dt);
    if (index < 0) index = 0;
    if (index >= acceleration.length) index = acceleration.length - 1;
    return -mass * acceleration[index];
  };
  const history = newmark(mass, stiffness, forceAt, dt, acceleration.length - 1, damping);
  const sd = Math.max(...history.displacement.map((value) => Math.abs(value)));
  let sa = 0;
  for (let index = 0; index < history.displacement.length; index += 1) {
    const absolute = Math.abs(-(damping * history.velocity[index] + stiffness * history.displacement[index]) / mass);
    if (absolute > sa) sa = absolute;
  }
  return { sd_m: sd, psv_m_per_s: omega * sd, psa_m_per_s2: omega * omega * sd, sa_abs_m_per_s2: sa, period_s: period };
}

export function shearFrequencies(mass = MASS_KG, stiffness = STIFFNESS_N_PER_M) {
  const ratio = stiffness / mass;
  return [
    Math.sqrt(ratio * (3 - Math.sqrt(5)) / 2),
    Math.sqrt(ratio * (3 + Math.sqrt(5)) / 2),
  ];
}

export function shearShapes() {
  return [
    [1, (1 + Math.sqrt(5)) / 2],
    [1, (1 - Math.sqrt(5)) / 2],
  ];
}

export function uniformShearFrequencies(storeys, mass = MASS_KG, stiffness = STIFFNESS_N_PER_M) {
  const scale = 2 * Math.sqrt(stiffness / mass);
  const values = [];
  for (let mode = 1; mode <= storeys; mode += 1) {
    values.push(scale * Math.sin((2 * mode - 1) * Math.PI / (4 * storeys + 2)));
  }
  return values;
}

export function uniformShearShape(storeys, mode) {
  const values = [];
  for (let level = 1; level <= storeys; level += 1) {
    values.push(Math.sin(level * (2 * mode - 1) * Math.PI / (2 * storeys + 1)));
  }
  return values;
}

export function shownShearMode(storeys, requested) {
  const count = Math.max(1, Math.round(Number(storeys)));
  const ask = Math.round(Number(requested));
  if (!Number.isFinite(count) || !Number.isFinite(ask)) {
    throw new Error("Mode and storey count must be finite.");
  }
  const mode = Math.min(Math.max(ask, 1), count);
  const shape = count === 2 ? shearShapes()[mode - 1] : uniformShearShape(count, mode);
  return { requested: ask, storeys: count, mode, shape, outside: ask !== mode };
}

function dotMass(left, right, mass) {
  return mass * (left[0] * right[0] + left[1] * right[1]);
}

export function participation(mass = MASS_KG) {
  const influence = [1, 1];
  const gamma = [];
  const effective = [];
  for (const shape of shearShapes()) {
    const modalMass = dotMass(shape, shape, mass);
    const load = dotMass(shape, influence, mass);
    gamma.push(load / modalMass);
    effective.push(load * load / modalMass);
  }
  return { gamma, effective_kg: effective, total_kg: effective[0] + effective[1] };
}

export function staticResponse(force = [1000, 1000], mass = MASS_KG, stiffness = STIFFNESS_N_PER_M) {
  const matrix = [[2 * stiffness, -stiffness], [-stiffness, stiffness]];
  const determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0];
  const floor = (matrix[1][1] * force[0] - matrix[0][1] * force[1]) / determinant;
  const roof = (matrix[0][0] * force[1] - matrix[1][0] * force[0]) / determinant;
  const shapes = shearShapes();
  const omegas = shearFrequencies(mass, stiffness);
  let modalRoof = 0;
  let mode1Roof = 0;
  shapes.forEach((shape, index) => {
    const modalMass = dotMass(shape, shape, mass);
    const modalStiffness = omegas[index] * omegas[index] * modalMass;
    const coordinate = (shape[0] * force[0] + shape[1] * force[1]) / modalStiffness;
    modalRoof += shape[1] * coordinate;
    if (index === 0) mode1Roof = shape[1] * coordinate;
  });
  return { floor_m: floor, roof_m: roof, modal_roof_m: modalRoof, mode1_roof_m: mode1Roof };
}

export function srss(peaks) {
  return Math.sqrt(peaks.reduce((sum, value) => sum + value * value, 0));
}

export function correlation(omegaI, omegaJ, zeta) {
  const beta = omegaI / omegaJ;
  const zeta2 = zeta * zeta;
  const numerator = 8 * zeta2 * (1 + beta) * beta ** 1.5;
  const denominator = (1 - beta * beta) ** 2 + 4 * zeta2 * beta * (1 + beta) ** 2;
  return numerator / denominator;
}

export function cqc(peaks, omegas, zeta) {
  let total = 0;
  for (let i = 0; i < peaks.length; i += 1) {
    for (let j = 0; j < peaks.length; j += 1) {
      const factor = i === j ? 1 : correlation(omegas[i], omegas[j], zeta);
      total += factor * peaks[i] * peaks[j];
    }
  }
  return Math.sqrt(total);
}

export function rayleighCoefficients(zeta, omegaI, omegaJ) {
  return {
    alpha: 2 * zeta * omegaI * omegaJ / (omegaI + omegaJ),
    beta: 2 * zeta / (omegaI + omegaJ),
  };
}

export function rayleighRatio(omega, alpha, beta) {
  return alpha / (2 * omega) + beta * omega / 2;
}

export function flexibleDiaphragm(stiffnessA = DIAPHRAGM_KA, stiffnessB = DIAPHRAGM_KB, diaphragm = DIAPHRAGM_KD, force = DIAPHRAGM_FORCE_N) {
  const matrix = [[stiffnessA + diaphragm, -diaphragm], [-diaphragm, stiffnessB + diaphragm]];
  const determinant = matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0];
  return {
    u_a_m: (matrix[1][1] * force - matrix[0][1] * force) / determinant,
    u_b_m: (matrix[0][0] * force - matrix[1][0] * force) / determinant,
  };
}

export function rigidDiaphragm(stiffnessA = DIAPHRAGM_KA, stiffnessB = DIAPHRAGM_KB, force = DIAPHRAGM_FORCE_N) {
  return (2 * force) / (stiffnessA + stiffnessB);
}

export function bilinearHistory(displacements, stiffness = STIFFNESS_N_PER_M, yieldForce = YIELD_FORCE_N, ratio = 0) {
  const tangent = ratio * stiffness;
  const hardening = ratio === 0 ? 0 : stiffness * tangent / (stiffness - tangent);
  let force = 0;
  let back = 0;
  let previous = displacements[0];
  const forces = [0];
  for (let index = 1; index < displacements.length; index += 1) {
    const displacement = displacements[index];
    const trial = force + stiffness * (displacement - previous);
    const over = Math.abs(trial - back) - yieldForce;
    if (over <= 0) force = trial;
    else {
      const direction = (trial - back) > 0 ? 1 : -1;
      const plastic = over / (stiffness + hardening);
      force = trial - stiffness * plastic * direction;
      back += hardening * plastic * direction;
    }
    forces.push(force);
    previous = displacement;
  }
  return forces;
}

export function residualDisplacement(peak = 0.02, stiffness = STIFFNESS_N_PER_M, yieldForce = YIELD_FORCE_N) {
  const yieldDisplacement = yieldForce / stiffness;
  if (peak <= yieldDisplacement) return 0;
  return peak - yieldForce / stiffness;
}

export function zeroForceDisplacement(peak = 0.02, steps = 80) {
  const samples = [];
  for (let index = 0; index <= steps; index += 1) samples.push(peak * index / steps);
  for (let index = 1; index <= steps; index += 1) samples.push(peak * (1 - 2 * index / steps));
  const forces = bilinearHistory(samples, STIFFNESS_N_PER_M, YIELD_FORCE_N, 0);
  for (let index = 1; index < samples.length; index += 1) {
    const previous = forces[index - 1];
    const force = forces[index];
    if (previous > 0 && force <= 0) {
      const span = previous - force;
      const fraction = span === 0 ? 0 : previous / span;
      return samples[index - 1] + fraction * (samples[index] - samples[index - 1]);
    }
  }
  throw new Error("The unload did not cross zero force.");
}

let cachedSeries = null;
function seriesOnce() {
  if (!cachedSeries) cachedSeries = syntheticSeries();
  return cachedSeries;
}

export function snapshot() {
  const omega = circularFrequency();
  const period = naturalPeriod();
  const omegaD = dampedFrequency();
  const dampedTime = Math.PI / omegaD;
  const dampedValue = freeResponse(dampedTime, ZETA);
  const quarter = undampedFree(period / 4);
  const energyStart = mechanicalEnergy(U0_M, 0);
  const energyQuarter = mechanicalEnergy(quarter, -U0_M * omega);
  const step = newmarkStepHistory(20);
  const errors = [4, 20, 80].map((count) => {
    const item = newmarkStepHistory(count);
    return Math.abs(item.displacement_m - item.exact_m);
  });
  const omegas = shearFrequencies();
  const shapes = shearShapes();
  const modal = participation();
  const statics = staticResponse();
  const rayleigh = rayleighCoefficients(ZETA, omegas[0], omegas[1]);
  const geometric = Math.sqrt(omegas[0] * omegas[1]);
  const flex = flexibleDiaphragm();
  const motion = seriesOnce();
  const reference = oscillatorPeaks(motion.acceleration_m_per_s2, motion.dt_s, period, ZETA);
  const hardened = bilinearHistory([0, 0.02], STIFFNESS_N_PER_M, YIELD_FORCE_N, 0.02);
  const stable = centralDifference(MASS_KG, STIFFNESS_N_PER_M, () => 0, period / 40, 80, 0.01, 0);
  const unstable = centralDifference(MASS_KG, STIFFNESS_N_PER_M, () => 0, 1.5 * (2 / omega), 80, 0.01, 0);
  const duration = significantDuration(motion);
  const base = harmonicBasePeaks(1);
  const three = uniformShearFrequencies(3);
  const peaks = [0.012, 0.004];
  const closeOmega = [10, 10.5];
  return {
    omega_n_rad_s: omega,
    period_s: period,
    frequency_hz: naturalFrequencyHz(),
    critical_damping_n_s_per_m: criticalDamping(),
    damping_n_s_per_m: dampingCoefficient(),
    omega_d_rad_s: omegaD,
    log_decrement: logarithmicDecrement(),
    free_quarter_m: quarter,
    free_half_m: undampedFree(period / 2),
    free_damped_half_cycle_m: dampedValue,
    free_damped_closed_m: Math.exp(-ZETA * omega * dampedTime) * (-U0_M),
    damped_half_cycle_s: dampedTime,
    energy_start_j: energyStart,
    energy_quarter_j: energyQuarter,
    static_m: FORCE_N / STIFFNESS_N_PER_M,
    resonance_amp_m: harmonicAmplitude(FORCE_N, 1, ZETA),
    resonance_phase_rad: harmonicPhase(1, ZETA),
    half_frequency_amp_m: harmonicAmplitude(FORCE_N, 0.5, ZETA),
    amplification_resonance: dynamicAmplification(1, ZETA),
    exact_half_m: exactStep(period / 2),
    newmark_half_m: step.displacement_m,
    newmark_error_4: errors[0],
    newmark_error_20: errors[1],
    newmark_error_80: errors[2],
    omega_1_rad_s: omegas[0],
    omega_2_rad_s: omegas[1],
    mode1_ratio: shapes[0][1],
    mode2_ratio: shapes[1][1],
    orthogonality_kg: dotMass(shapes[0], shapes[1], MASS_KG),
    effective_1_kg: modal.effective_kg[0],
    effective_2_kg: modal.effective_kg[1],
    effective_sum_kg: modal.total_kg,
    gamma_1: modal.gamma[0],
    gamma_2: modal.gamma[1],
    modal_mass_1_kg: dotMass(shapes[0], shapes[0], MASS_KG),
    floor_static_m: statics.floor_m,
    roof_static_m: statics.roof_m,
    roof_modal_m: statics.modal_roof_m,
    roof_mode1_m: statics.mode1_roof_m,
    srss_m: srss(peaks),
    cqc_separated_m: cqc(peaks, omegas, ZETA),
    cqc_close_m: cqc([1, 1], closeOmega, ZETA),
    cqc_close_rho: correlation(closeOmega[0], closeOmega[1], ZETA),
    rayleigh_alpha_per_s: rayleigh.alpha,
    rayleigh_beta_s: rayleigh.beta,
    rayleigh_zeta_1: rayleighRatio(omegas[0], rayleigh.alpha, rayleigh.beta),
    rayleigh_zeta_2: rayleighRatio(omegas[1], rayleigh.alpha, rayleigh.beta),
    rayleigh_zeta_geometric: rayleighRatio(geometric, rayleigh.alpha, rayleigh.beta),
    diaphragm_ua_m: flex.u_a_m,
    diaphragm_ub_m: flex.u_b_m,
    diaphragm_rigid_m: rigidDiaphragm(),
    residual_plastic_m: residualDisplacement(),
    unload_zero_force_m: zeroForceDisplacement(),
    hardened_peak_n: hardened.at(-1),
    pga_m_per_s2: motion.pga_m_per_s2,
    synthetic_mean_m_per_s2: motion.mean_m_per_s2,
    synthetic_samples: motion.samples,
    squared_accel_m2_per_s3: cumulativeSquared(motion),
    arias_m_per_s: ariasIntensity(motion),
    significant_duration_s: duration.duration_s,
    spectrum_sd_m: reference.sd_m,
    spectrum_psa_m_per_s2: reference.psa_m_per_s2,
    spectrum_sa_m_per_s2: reference.sa_abs_m_per_s2,
    half_sine_peak_m_per_s2: halfSine(PULSE_S / 2),
    harmonic_base_psa_m_per_s2: base.psa_m_per_s2,
    harmonic_base_sa_m_per_s2: base.sa_m_per_s2,
    plastic_refusal_n: 3000,
    three_omega_1_rad_s: three[0],
    three_period_1_s: 2 * Math.PI / three[0],
    central_stable_peak_m: Math.max(...stable.map((value) => Math.abs(value))),
    central_unstable_peak_m: Math.max(...unstable.map((value) => Math.abs(value))),
    central_limit_s: 2 / omega,
  };
}
