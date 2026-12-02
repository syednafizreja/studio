/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Teaching model for Course 03. The same relations are in python/maths.py.
   A scalar spring-mass oscillator written for class.
   Not a building, not a modal analysis, and not a research result. */

export const MASS_KG = 2;
export const STIFFNESS_N_PER_M = 200;
export const DAMPING_N_S_PER_M = 4;
export const X0_M = 0.02;
export const V0_M_S = 0;
export const TIP_LOAD_N = 1000;
export const TIP_LENGTH_M = 2;
export const TIP_MODULUS_PA = 200e9;
export const TIP_INERTIA_M4 = 1e-5;
export const SECTION_B_M = 0.2;
export const SECTION_H_M = 0.4;
export const LOAD_W_KN_PER_M = 12;
export const LOAD_LENGTH_M = 4;
export const COVER_A = 8;
export const COVER_B = 18;
export const CUBIC_BETA_N_PER_M3 = 50000;
export const CUBIC_FORCE_N = 10;
export const FORCE_N = 2;
export const OFF_RESONANCE_RAD_S = 5;
export const MOTION_QUADRATIC = 1;
export const MOTION_LINEAR = 3;

export const LESSONS = [
  ["00", "Mathematical modelling and functions"],
  ["01", "Algebraic foundations"],
  ["02", "Limits and continuity"],
  ["03", "Derivatives from first principles"],
  ["04", "Differentiation rules"],
  ["05", "Applications of derivatives"],
  ["06", "Integration from first principles"],
  ["07", "Engineering applications of integration"],
  ["08", "Trigonometric and exponential functions"],
  ["09", "Multivariable functions"],
  ["10", "Multiple integration"],
  ["11", "First-order differential equations"],
  ["12", "Second-order differential equations"],
  ["13", "Vibrations and dynamics foundations"],
  ["14", "Numerical solutions of differential equations"],
  ["15", "Integrated oscillator project"],
];

export function motion(t) {
  return MOTION_QUADRATIC * t * t + MOTION_LINEAR * t;
}

export function motionVelocity(t) {
  return 2 * MOTION_QUADRATIC * t + MOTION_LINEAR;
}

export function motionAcceleration() {
  return 2 * MOTION_QUADRATIC;
}

export function forwardDifference(f, x, h) {
  if (h === 0) throw new Error("a difference quotient needs a nonzero step");
  return (f(x + h) - f(x)) / h;
}

export function centralDifference(f, x, h) {
  if (h === 0) throw new Error("a central difference needs a nonzero step");
  return (f(x + h) - f(x - h)) / (2 * h);
}

export function coverCost(thickness) {
  if (thickness <= 0) throw new Error("thickness must be positive");
  return COVER_A * thickness + COVER_B / thickness;
}

export function coverCostDerivative(thickness) {
  if (thickness <= 0) throw new Error("thickness must be positive");
  return COVER_A - COVER_B / (thickness * thickness);
}

export function coverCostSecond(thickness) {
  if (thickness <= 0) throw new Error("thickness must be positive");
  return (2 * COVER_B) / thickness ** 3;
}

export function coverOptimum() {
  return Math.sqrt(COVER_B / COVER_A);
}

export function newton(f, df, x0, steps) {
  if (steps < 1) throw new Error("Newton needs at least one step");
  let x = x0;
  const history = [x];
  for (let i = 0; i < steps; i += 1) {
    const slope = df(x);
    if (slope === 0) throw new Error("the tangent is horizontal");
    x = x - f(x) / slope;
    history.push(x);
  }
  return history;
}

export function squareResidual(x) {
  return x * x - 2;
}

export function squareSlope(x) {
  return 2 * x;
}

export function cubicResidual(x) {
  return STIFFNESS_N_PER_M * x + CUBIC_BETA_N_PER_M3 * x * x * x - CUBIC_FORCE_N;
}

export function cubicSlope(x) {
  return STIFFNESS_N_PER_M + 3 * CUBIC_BETA_N_PER_M3 * x * x;
}

export function springWork(displacementM, stiffness = STIFFNESS_N_PER_M) {
  return 0.5 * stiffness * displacementM * displacementM;
}

export function uniformResultantKN(intensity = LOAD_W_KN_PER_M, length = LOAD_LENGTH_M) {
  return intensity * length;
}

export function uniformCentroidM(length = LOAD_LENGTH_M) {
  return 0.5 * length;
}

export function triangularResultantKN(peak = LOAD_W_KN_PER_M, length = LOAD_LENGTH_M) {
  return 0.5 * peak * length;
}

export function triangularCentroidM(length = LOAD_LENGTH_M) {
  return (2 / 3) * length;
}

export function tipDisplacement(
  loadN = TIP_LOAD_N,
  lengthM = TIP_LENGTH_M,
  modulusPa = TIP_MODULUS_PA,
  inertiaM4 = TIP_INERTIA_M4,
) {
  return (loadN * lengthM ** 3) / (3 * modulusPa * inertiaM4);
}

export function tipPartialLength(
  loadN = TIP_LOAD_N,
  lengthM = TIP_LENGTH_M,
  modulusPa = TIP_MODULUS_PA,
  inertiaM4 = TIP_INERTIA_M4,
) {
  return (loadN * lengthM * lengthM) / (modulusPa * inertiaM4);
}

export function secondMoment(breadth = SECTION_B_M, depth = SECTION_H_M) {
  return (breadth * depth ** 3) / 12;
}

export function partialBreadth(depth = SECTION_H_M) {
  return depth ** 3 / 12;
}

export function partialDepth(breadth = SECTION_B_M, depth = SECTION_H_M) {
  return (breadth * depth * depth) / 4;
}

export function sectionGradient(breadth = SECTION_B_M, depth = SECTION_H_M) {
  return [partialBreadth(depth), partialDepth(breadth, depth)];
}

export function directionalDerivative(grad, angleRad) {
  return grad[0] * Math.cos(angleRad) + grad[1] * Math.sin(angleRad);
}

export function riemann(f, a, b, n, rule) {
  if (n < 1) throw new Error("a Riemann sum needs at least one panel");
  const width = (b - a) / n;
  let total = 0;
  for (let i = 0; i < n; i += 1) {
    let sample;
    if (rule === "left") sample = a + i * width;
    else if (rule === "right") sample = a + (i + 1) * width;
    else if (rule === "mid") sample = a + (i + 0.5) * width;
    else throw new Error("rule must be left, right, or mid");
    total += f(sample) * width;
  }
  return total;
}

export function trapezoid(f, a, b, n) {
  if (n < 1) throw new Error("trapezoidal integration needs at least one panel");
  const width = (b - a) / n;
  let total = 0.5 * (f(a) + f(b));
  for (let i = 1; i < n; i += 1) total += f(a + i * width);
  return total * width;
}

export function simpson(f, a, b, n) {
  if (n < 2 || n % 2 !== 0) throw new Error("Simpson's rule needs a positive even number of panels");
  const width = (b - a) / n;
  let total = f(a) + f(b);
  for (let i = 1; i < n; i += 1) {
    const weight = i % 2 ? 4 : 2;
    total += weight * f(a + i * width);
  }
  return (total * width) / 3;
}

export function naturalFrequency(stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  if (mass <= 0 || stiffness < 0) throw new Error("mass must be positive and stiffness must not be negative");
  return Math.sqrt(stiffness / mass);
}

export function dampingRatio(damping = DAMPING_N_S_PER_M, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  return damping / (2 * Math.sqrt(stiffness * mass));
}

export function dampedFrequency(damping = DAMPING_N_S_PER_M, stiffness = STIFFNESS_N_PER_M, mass = MASS_KG) {
  const wn = naturalFrequency(stiffness, mass);
  const zeta = dampingRatio(damping, stiffness, mass);
  const gap = 1 - zeta * zeta;
  if (gap <= 0) throw new Error("the damped frequency is real only when zeta < 1");
  return wn * Math.sqrt(gap);
}

export function characteristic(mass, damping, stiffness) {
  const disc = damping * damping - 4 * mass * stiffness;
  const real = -damping / (2 * mass);
  if (disc > 0) {
    const split = Math.sqrt(disc) / (2 * mass);
    return { kind: "overdamped", real, imag: 0, r1: real + split, r2: real - split };
  }
  if (disc === 0) return { kind: "critical", real, imag: 0, r1: real, r2: real };
  const imag = Math.sqrt(-disc) / (2 * mass);
  return { kind: "underdamped", real, imag, r1: real, r2: real };
}

export function freeResponse(
  t,
  mass = MASS_KG,
  damping = DAMPING_N_S_PER_M,
  stiffness = STIFFNESS_N_PER_M,
  x0 = X0_M,
  v0 = V0_M_S,
) {
  const wn = naturalFrequency(stiffness, mass);
  const zeta = dampingRatio(damping, stiffness, mass);
  let x;
  let v;
  if (zeta < 1) {
    const wd = wn * Math.sqrt(1 - zeta * zeta);
    const decay = Math.exp(-zeta * wn * t);
    const amplitude = x0;
    const slope = (v0 + zeta * wn * x0) / wd;
    const cosine = Math.cos(wd * t);
    const sine = Math.sin(wd * t);
    x = decay * (amplitude * cosine + slope * sine);
    v = -zeta * wn * x + decay * (-amplitude * wd * sine + slope * wd * cosine);
  } else if (zeta === 1) {
    const decay = Math.exp(-wn * t);
    const amplitude = x0;
    const slope = v0 + wn * x0;
    x = (amplitude + slope * t) * decay;
    v = slope * decay - wn * x;
  } else {
    const roots = characteristic(mass, damping, stiffness);
    const { r1, r2 } = roots;
    const c1 = (v0 - r2 * x0) / (r1 - r2);
    const c2 = x0 - c1;
    x = c1 * Math.exp(r1 * t) + c2 * Math.exp(r2 * t);
    v = c1 * r1 * Math.exp(r1 * t) + c2 * r2 * Math.exp(r2 * t);
  }
  const a = (-damping * v - stiffness * x) / mass;
  return { x, v, a };
}

export function energy(x, v, mass = MASS_KG, stiffness = STIFFNESS_N_PER_M) {
  return 0.5 * mass * v * v + 0.5 * stiffness * x * x;
}

export function steadyAmplitude(
  forceN,
  omega,
  mass = MASS_KG,
  damping = DAMPING_N_S_PER_M,
  stiffness = STIFFNESS_N_PER_M,
) {
  const elastic = stiffness - mass * omega * omega;
  const viscous = damping * omega;
  return forceN / Math.sqrt(elastic * elastic + viscous * viscous);
}

export function steadyPhase(omega, mass = MASS_KG, damping = DAMPING_N_S_PER_M, stiffness = STIFFNESS_N_PER_M) {
  return Math.atan2(damping * omega, stiffness - mass * omega * omega);
}

export function magnification(forceN, omega, mass = MASS_KG, damping = DAMPING_N_S_PER_M, stiffness = STIFFNESS_N_PER_M) {
  const stat = forceN / stiffness;
  return steadyAmplitude(forceN, omega, mass, damping, stiffness) / stat;
}

export function oscillatorDeriv(t, y, mass, damping, stiffness, force) {
  const [x, v] = y;
  const a = (force(t) - damping * v - stiffness * x) / mass;
  return [v, a];
}

function add(y, k, scale) {
  return [y[0] + scale * k[0], y[1] + scale * k[1]];
}

export function eulerStep(y, dt, deriv, t) {
  return add(y, deriv(t, y), dt);
}

export function heunStep(y, dt, deriv, t) {
  const k1 = deriv(t, y);
  const trial = add(y, k1, dt);
  const k2 = deriv(t + dt, trial);
  return [y[0] + 0.5 * dt * (k1[0] + k2[0]), y[1] + 0.5 * dt * (k1[1] + k2[1])];
}

export function rk4Step(y, dt, deriv, t) {
  const k1 = deriv(t, y);
  const k2 = deriv(t + 0.5 * dt, add(y, k1, 0.5 * dt));
  const k3 = deriv(t + 0.5 * dt, add(y, k2, 0.5 * dt));
  const k4 = deriv(t + dt, add(y, k3, dt));
  return [
    y[0] + (dt / 6) * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]),
    y[1] + (dt / 6) * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1]),
  ];
}

export function integrate(step, y0, t0, dt, n, deriv) {
  let y = [y0[0], y0[1]];
  const rows = [[t0, y[0], y[1]]];
  let t = t0;
  for (let i = 0; i < n; i += 1) {
    y = step(y, dt, deriv, t);
    t = t0 + (i + 1) * dt;
    rows.push([t, y[0], y[1]]);
  }
  return rows;
}

export function undampedPeriodError(step, n = 200) {
  const mass = MASS_KG;
  const stiffness = STIFFNESS_N_PER_M;
  const period = (2 * Math.PI) / naturalFrequency(stiffness, mass);
  const dt = period / n;
  const deriv = (t, y) => oscillatorDeriv(t, y, mass, 0, stiffness, () => 0);
  const rows = integrate(step, [X0_M, V0_M_S], 0, dt, n, deriv);
  const [tEnd, xNum] = rows[rows.length - 1];
  const exact = freeResponse(tEnd, mass, 0, stiffness, X0_M, V0_M_S);
  return Math.abs(xNum - exact.x);
}

export function eulerEnergyRatio(n = 50) {
  const mass = MASS_KG;
  const stiffness = STIFFNESS_N_PER_M;
  const period = (2 * Math.PI) / naturalFrequency(stiffness, mass);
  const dt = period / n;
  const deriv = (t, y) => oscillatorDeriv(t, y, mass, 0, stiffness, () => 0);
  const rows = integrate(eulerStep, [X0_M, V0_M_S], 0, dt, n, deriv);
  const [, x, v] = rows[rows.length - 1];
  return energy(x, v, mass, stiffness) / energy(X0_M, V0_M_S, mass, stiffness);
}

export function scalarExact(t, x0 = X0_M, rate = 2) {
  return x0 * Math.exp(-rate * t);
}

export function scalarEuler(x0, rate, dt, n) {
  let x = x0;
  for (let i = 0; i < n; i += 1) x = x + dt * (-rate * x);
  return x;
}

export function forceDimensionsOk() {
  const newton = [1, 1, -2];
  const mass = [1, 0, 0];
  const acceleration = [0, 1, -2];
  const damping = [1, 0, -1];
  const velocity = [0, 1, -1];
  const stiffness = [1, 0, -2];
  const displacement = [0, 1, 0];
  const zip = (left, right, op) => left.map((value, i) => op(value, right[i]));
  const inertia = zip(mass, acceleration, (a, b) => a + b);
  const dashpot = zip(damping, velocity, (a, b) => a + b);
  const spring = zip(stiffness, displacement, (a, b) => a + b);
  const frequency = [0, 0, -1];
  const kOverM = zip(stiffness, mass, (a, b) => a - b);
  const sqrtKOverM = kOverM.map((value) => value / 2);
  const same = (left, right) => left.every((value, i) => value === right[i]);
  return same(inertia, newton) && same(dashpot, newton) && same(spring, newton) && same(sqrtKOverM, frequency);
}

export function snapshot() {
  const roots = newton(squareResidual, squareSlope, 1, 6);
  const cubic = newton(cubicResidual, cubicSlope, 0.05, 8);
  const free = freeResponse(0);
  const wn = naturalFrequency();
  const quarter = Math.PI / (2 * wn);
  const atQuarter = freeResponse(quarter, MASS_KG, 0, STIFFNESS_N_PER_M, X0_M, V0_M_S);
  return {
    s_at_2: motion(2),
    v_at_2: motionVelocity(2),
    a_constant: motionAcceleration(),
    quotient_t2_h01: forwardDifference(motion, 2, 0.1),
    central_at_1: centralDifference(motion, 1, 1e-3),
    forward_error_h: forwardDifference(motion, 2, 0.1) - motionVelocity(2),
    work_j: springWork(X0_M),
    uniform_resultant_kN: uniformResultantKN(),
    uniform_centroid_m: uniformCentroidM(),
    triangular_resultant_kN: triangularResultantKN(),
    triangular_centroid_m: triangularCentroidM(),
    tip_m: tipDisplacement(),
    tip_partial_length: tipPartialLength(),
    section_i: secondMoment(),
    partial_b: partialBreadth(),
    partial_h: partialDepth(),
    omega_n: wn,
    zeta: dampingRatio(),
    omega_d: dampedFrequency(),
    x_at_0: free.x,
    v_at_0: free.v,
    a_at_0: free.a,
    x_undamped_quarter: atQuarter.x,
    energy_j: energy(X0_M, V0_M_S),
    cover_t: coverOptimum(),
    cover_cost: coverCost(coverOptimum()),
    newton_residual: squareResidual(roots[roots.length - 1]),
    cubic_residual: cubicResidual(cubic[cubic.length - 1]),
    cubic_root: cubic[cubic.length - 1],
    euler_scalar: scalarEuler(X0_M, 2, 0.1, 5),
    exact_scalar: scalarExact(0.5),
    rk4_period_error: undampedPeriodError(rk4Step, 200),
    heun_period_error: undampedPeriodError(heunStep, 200),
    euler_period_error: undampedPeriodError(eulerStep, 200),
    euler_energy_ratio: eulerEnergyRatio(50),
    resonance_amplitude: steadyAmplitude(FORCE_N, wn),
    magnification: magnification(FORCE_N, wn),
    off_resonance_amplitude: steadyAmplitude(FORCE_N, OFF_RESONANCE_RAD_S),
    simpson_cubic_exact: simpson((t) => t * t, 0, 1, 2),
    trapezoid_two_panels: trapezoid((t) => t * t, 0, 1, 2),
    dimensions_ok: forceDimensionsOk() ? 1 : 0,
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
