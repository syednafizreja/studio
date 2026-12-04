/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser twin of the classroom beam. Not the Python package.
   The linear congruential step matches academy_repro.sampling. */

export const LESSONS = [
  ["00", "00-reproducible.html", "What makes computational research reproducible?"],
  ["01", "01-script.html", "From a script to a research software project"],
  ["02", "02-anatomy.html", "Anatomy of a well-structured engineering repository"],
  ["03", "03-git.html", "Git fundamentals: commits, branches, diffs, and history"],
  ["04", "04-commits.html", "Writing meaningful commits and reviewing changes"],
  ["05", "05-configuration.html", "Separating scientific inputs, configuration, and code"],
  ["06", "06-environments.html", "Python environments, dependencies, and version control"],
  ["07", "07-lockfiles.html", "Lockfiles, dependency drift, and environment provenance"],
  ["08", "08-seeds.html", "Deterministic computation, random seeds, and stochastic studies"],
  ["09", "09-hashes.html", "Data provenance, file integrity, and cryptographic hashes"],
  ["10", "10-tests.html", "Testing fundamentals: unit, integration, and regression tests"],
  ["11", "11-invariants.html", "Engineering tests: analytical benchmarks and numerical invariants"],
  ["12", "12-metamorphic.html", "Property-based and metamorphic testing for numerical models"],
  ["13", "13-notebooks.html", "Reproducible notebooks and separation of exploration from production code"],
  ["14", "14-logging.html", "Logging, diagnostics, exceptions, and failure transparency"],
  ["15", "15-ci.html", "Continuous integration with GitHub Actions"],
  ["16", "16-packaging.html", "Packaging Python research software and building a command-line interface"],
  ["17", "17-manifest.html", "Experiment metadata, provenance manifests, and result traceability"],
  ["18", "18-containers.html", "Containers and portable computational environments"],
  ["19", "19-archive.html", "Releases, archival, licensing, citation, and long-term preservation"],
  ["20", "20-capstone.html", "Integrated capstone: build and audit a reproducible engineering experiment"],
];

export const DEFAULTS = Object.freeze({
  span_m: 8,
  load_N_per_m: 12000,
  elastic_modulus_Pa: 210000000000,
  second_moment_m4: 0.0002,
  section_depth_m: 0.3,
  seed: 14,
  sample_count: 24,
  load_log_sigma: 0.05,
  modulus_log_sigma: 0.03,
});

export function lcg(state) {
  return (Math.imul(1664525, state) + 1013904223) >>> 0;
}

function unit(state) {
  const next = lcg(state);
  return [next, (next + 0.5) / 4294967296];
}

export function standardNormal(state) {
  const [s1, u1] = unit(state);
  const [s2, u2] = unit(s1);
  const draw = Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
  return [s2, draw];
}

export function reactionsN(span, load) {
  const left = (load * span) / 2;
  return [left, left];
}

export function midspanMomentNm(span, load) {
  return (load * span * span) / 8;
}

export function midspanStressPa(config) {
  return (midspanMomentNm(config.span_m, config.load_N_per_m) * (config.section_depth_m / 2)) / config.second_moment_m4;
}

export function midspanDeflectionClosedM(config) {
  const w = config.load_N_per_m;
  const length = config.span_m;
  const ei = config.elastic_modulus_Pa * config.second_moment_m4;
  return (5 * w * length ** 4) / (384 * ei);
}

export function midspanDeflectionIntegratedM(config, panels = 800) {
  const length = config.span_m;
  const load = config.load_N_per_m;
  const ei = config.elastic_modulus_Pa * config.second_moment_m4;
  const dx = length / panels;
  const kappa = [];
  for (let index = 0; index <= panels; index += 1) {
    const x = index * dx;
    const moment = ((load * length) / 2) * x - (load * x * x) / 2;
    kappa.push(-moment / ei);
  }
  const slope = [0];
  for (let index = 0; index < panels; index += 1) {
    slope.push(slope[index] + 0.5 * (kappa[index] + kappa[index + 1]) * dx);
  }
  const disp = [0];
  for (let index = 0; index < panels; index += 1) {
    disp.push(disp[index] + 0.5 * (slope[index] + slope[index + 1]) * dx);
  }
  const slope0 = -disp[panels] / length;
  const mid = panels / 2;
  return disp[mid] + slope0 * (mid * dx);
}

function vary(config, loadFactor, modulusFactor) {
  return {
    ...config,
    load_N_per_m: config.load_N_per_m * loadFactor,
    elastic_modulus_Pa: config.elastic_modulus_Pa * modulusFactor,
  };
}

export function samples(config) {
  let state = config.seed >>> 0;
  const rows = [];
  for (let index = 0; index < config.sample_count; index += 1) {
    let zLoad;
    let zModulus;
    [state, zLoad] = standardNormal(state);
    [state, zModulus] = standardNormal(state);
    const loadFactor = Math.exp(config.load_log_sigma * zLoad);
    const modulusFactor = Math.exp(config.modulus_log_sigma * zModulus);
    const local = vary(config, loadFactor, modulusFactor);
    rows.push({
      index,
      loadFactor,
      modulusFactor,
      load_N_per_m: local.load_N_per_m,
      elastic_modulus_Pa: local.elastic_modulus_Pa,
      midspan_deflection_down_m: midspanDeflectionClosedM(local),
    });
  }
  return rows;
}

export function formatNumber(value, digits = 6) {
  if (!Number.isFinite(value)) return "not a number";
  return Number(value).toFixed(digits);
}

export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function snapshot() {
  const config = { ...DEFAULTS };
  const [reaction] = reactionsN(config.span_m, config.load_N_per_m);
  const drawn = samples(config);
  const mean = drawn.reduce((sum, row) => sum + row.midspan_deflection_down_m, 0) / drawn.length;
  return {
    span_m: config.span_m,
    load_N_per_m: config.load_N_per_m,
    elastic_modulus_Pa: config.elastic_modulus_Pa,
    second_moment_m4: config.second_moment_m4,
    section_depth_m: config.section_depth_m,
    reaction_N: reaction,
    moment_Nm: midspanMomentNm(config.span_m, config.load_N_per_m),
    stress_Pa: midspanStressPa(config),
    deflection_m: midspanDeflectionClosedM(config),
    integrated_deflection_m: midspanDeflectionIntegratedM(config),
    seed: config.seed,
    sample_count: config.sample_count,
    first_load_N_per_m: drawn[0].load_N_per_m,
    sample_deflection_mean_m: mean,
    equilibrium_residual_N: reaction + reaction - config.load_N_per_m * config.span_m,
  };
}

export async function sha256Hex(text) {
  if (!globalThis.crypto || !crypto.subtle) return null;
  const bytes = new TextEncoder().encode(text);
  const digest = await crypto.subtle.digest("SHA-256", bytes);
  return [...new Uint8Array(digest)].map((part) => part.toString(16).padStart(2, "0")).join("");
}
