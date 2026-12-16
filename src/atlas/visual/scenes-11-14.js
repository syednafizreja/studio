/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Courses 11 to 14. Each picture calls that course's module. */

import { el, mpa, num, svg } from "./kit.js";
import {
  elasticModuli,
  nitiParams,
  nitiUpdate,
  plasticUpdate,
  principal2d,
} from "../../../courses/11-computational-materials/js/materials.js";
import {
  carbonKg,
  feasible,
  gridPoints,
  monteCarloSeries,
  peakStressMPa,
  response,
  teachingGp,
} from "../../../courses/12-engineering-optimisation/js/opt.js";
import {
  DISTANCE_KM,
  LONG_DISTANCE_KM,
  steelMassKg,
  steelModules,
  steelResponse,
  STEEL_AREA_M2,
  rcResponse,
} from "../../../courses/13-sustainable-engineering/js/lca.js";
import {
  DEFAULTS,
  midspanDeflectionClosedM,
  midspanDeflectionIntegratedM,
  reactionsN,
  samples,
} from "../../../courses/14-research-software-reproducibility/js/repro.js";

const FLOW = ["Inputs", "Configuration", "Source", "Execution", "Results", "Tests", "Manifest"];

export const laterScenes = {
  elastic,
  identify,
  "opt-space": optSpace,
  "opt-slope": optSlope,
  "opt-mc": optMonte,
  "opt-gp": optGp,
  "opt-pareto": optPareto,
  "opt-read": optRead,
  "lca-unit": lcaUnit,
  "lca-boundary": lcaBoundary,
  "lca-stages": lcaStages,
  "lca-member": lcaMember,
  "lca-distance": lcaDistance,
  "lca-limit": lcaLimit,
  "repro-flow": reproFlow,
  "repro-config": reproConfig,
  "repro-seed": reproSeed,
  "repro-mark": reproMark,
  "repro-compare": reproCompare,
  "repro-manifest": reproManifest,
};

function elastic(state, set) {
  const strain = state.strain ?? 0.001;
  const young = 200000;
  const stress = young * strain;
  const moduli = elasticModuli(200e9, 0.3);
  const principal = principal2d(stress, 0, stress / 5);
  return model({
    svg: svg(`<line x1="40" y1="170" x2="480" y2="40" stroke="#93c5fd"/><circle cx="${40 + strain * 90000}" cy="${170 - stress / 8}" r="4" fill="#fdba74"/>`, "Linear elastic stress and strain"),
    controls: slider(set, "strain", "Strain", "", strain, 0, 0.002, 0.0001),
    rows: [
      ["Axial stress", `${num(stress, 2)} MPa`],
      ["Shear modulus", mpa(moduli.shear)],
      ["Major principal", `${num(principal.major, 2)} MPa`],
    ],
    equation: "sigma = E epsilon, with E = 200000 MPa in this picture. Shear modulus is elasticModuli. Principals are principal2d.",
    explain: "This is a classroom elastic line. It is not a calibrated alloy and not a laboratory test.",
    assumptions: "Poisson's ratio 0.3 is the argument passed to elasticModuli. No yield, no internal variable.",
    misconception: "Matching a straight line is not a material calibration.",
    predict: choice("If the strain increases inside this line, the axial stress", "up", "The classroom modulus is constant, so stress rises with strain."),
  }, state);
}

function identify(state, set) {
  const strain = state.strain ?? 0.02;
  const base = nitiUpdate(strain, 0, nitiParams());
  const shifted = nitiUpdate(strain, 0, nitiParams({ E: nitiParams().E * 1.25 }));
  return model({
    svg: svg(`<text x="30" y="80" fill="#e7eef3">classroom E</text><text x="30" y="120" fill="#67e8f9">${num(base.stress, 1)} MPa</text><text x="260" y="80" fill="#fdba74">E times 1.25</text><text x="260" y="120" fill="#fdba74">${num(shifted.stress, 1)} MPa</text>`, "Two classroom parameter sets"),
    controls: slider(set, "strain", "Strain", "", strain, 0, 0.05, 0.002),
    rows: [
      ["Classroom stress", `${num(base.stress, 2)} MPa`],
      ["Perturbed stress", `${num(shifted.stress, 2)} MPa`],
      ["Classroom z", num(base.z, 4)],
    ],
    equation: "Both calls are nitiUpdate from z = 0. The second only changes E.",
    explain: "Moving E shows that the classroom map depends on its parameters. It does not identify those parameters from a test, and it is not the structural fuse.",
    assumptions: "nitiParams are the course defaults, already in MPa. No laboratory curve is loaded.",
    misconception: "A second parameter set chosen in the page is not an inverse identification and not a confidence interval.",
    predict: choice("Changing E changes the stress the map returns", "up", "The trial stress uses E, so the returned stress can change. Read both columns after you choose."),
  }, state);
}

function optSpace(state, set) {
  const breadth = state.breadth ?? 0.12;
  const depth = state.depth ?? 0.3;
  const item = response(breadth, depth);
  const points = gridPoints();
  const marks = points.map((point) => {
    const x = 60 + ((point.breadth - 0.08) / 0.16) * 180;
    const y = 180 - ((point.depth - 0.16) / 0.4) * 140;
    const colour = point.feasible ? "#5eead4" : "#fdba74";
    return `<circle cx="${x}" cy="${y}" r="5" fill="${colour}"/>`;
  }).join("");
  return model({
    svg: svg(`${marks}<text x="300" y="40" fill="#c5d2dc">teal feasible, coral not</text>`, "Teaching section grid"),
    controls: [
      ...slider(set, "breadth", "Breadth", "m", breadth, 0.08, 0.24, 0.01),
      ...slider(set, "depth", "Depth", "m", depth, 0.16, 0.55, 0.01),
    ],
    rows: [
      ["Stress", `${num(item.stress, 2)} MPa`],
      ["Carbon", `${num(item.carbon, 1)} kg`],
      ["Feasible", item.stressFeasible && item.deflectionFeasible ? "yes" : "no"],
    ],
    equation: "response and feasible in opt.js. Stress limit 120 MPa. Deflection limit span/250.",
    explain: "Breadth and depth are the design variables. Carbon and stress are two results of the same section. The page does not run pymoo.",
    assumptions: "Span 6 m, live load 40 kN/m, steel 7850 kg/m3, E = 200 GPa, carbon factor 1.55. A screening section, not a building.",
    misconception: "A point inside the grid is not an optimum. Feasible means the two classroom limits, not a code check.",
    predict: choice("Increasing the depth at fixed breadth usually lowers the bending stress", "up", "The section modulus grows with depth squared in this beam formula, so the peak stress falls."),
  }, state);
}

function optSlope(state, set) {
  const depth = state.depth ?? 0.3;
  const step = 0.001;
  const slope = (peakStressMPa(0.12, depth + step) - peakStressMPa(0.12, depth - step)) / (2 * step);
  return model({
    svg: svg(`<text x="40" y="100" fill="#e7eef3">d(stress)/d(depth)</text><text x="40" y="140" fill="#67e8f9">${num(slope, 2)} MPa/m</text>`, "Central difference of peak stress"),
    controls: slider(set, "depth", "Depth", "m", depth, 0.18, 0.5, 0.01),
    rows: [["Central difference", `${num(slope, 3)} MPa per m`], ["Stress", `${num(peakStressMPa(0.12, depth), 2)} MPa`]],
    equation: "A central difference of peakStressMPa at breadth 0.12 m. Step 1 mm.",
    explain: "The slope says how the classroom stress moves when the depth moves. It is not a gradient from an external optimiser.",
    assumptions: "Breadth stays at 0.12 m. The live load stays at the course default.",
    misconception: "A negative slope does not mean the section is optimal.",
    predict: choice("The stress slope with respect to depth is", "down", "Deeper sections lower this bending stress, so the difference is negative."),
  }, state);
}

function optMonte(state, set) {
  const seed = state.seed ?? 7;
  const draw = monteCarloSeries(seed, 32);
  const mean = draw.reduce((sum, value) => sum + value, 0) / draw.length;
  const over = draw.filter((value) => value > 120).length / draw.length;
  return model({
    svg: svg(draw.slice(0, 16).map((value, index) => `<line x1="${40 + index * 28}" y1="180" x2="${40 + index * 28}" y2="${180 - value}" stroke="#93c5fd"/>`).join(""), "Stress samples"),
    controls: slider(set, "seed", "Seed", "", seed, 1, 20, 1),
    rows: [["Mean stress", `${num(mean, 2)} MPa`], ["Share above 120 MPa", num(over, 3)]],
    equation: "monteCarloSeries. Live load is drawn between 20 kN/m and 60 kN/m. The section stays 0.12 m by 0.3 m.",
    explain: "The seed changes the sample. It does not change the beam formula. Thirty-two draws are not a reliability proof.",
    assumptions: "Uniform draw on the live load only. Breadth and depth are fixed.",
    misconception: "A different seed is not a different structure.",
    predict: choice("Changing the seed changes the section size", "same", "The section stays 0.12 m by 0.3 m. Only the sampled live load changes."),
  }, state);
}

function optGp(state, set) {
  const depth = state.depth ?? 0.36;
  const fit = teachingGp(depth);
  return model({
    svg: svg(`<text x="30" y="80" fill="#93c5fd">surrogate ${num(fit.mean, 1)}</text><text x="30" y="120" fill="#e7eef3">beam ${num(fit.truth, 1)}</text><text x="30" y="160" fill="#fdba74">gap ${num(fit.absError, 2)} MPa</text>`, "Surrogate mean beside the beam stress"),
    controls: slider(set, "depth", "Query depth", "m", depth, 0.16, 0.55, 0.02),
    rows: [["Surrogate mean", `${num(fit.mean, 2)} MPa`], ["Beam stress", `${num(fit.truth, 2)} MPa`], ["Absolute gap", `${num(fit.absError, 3)} MPa`]],
    equation: "teachingGp mean against peakStressMPa at breadth 0.12 m.",
    explain: "The surrogate is trained on five depths. The beam function is the original analysis. Where they differ, the beam number is the check.",
    assumptions: "This is a classroom Gaussian process, not the diagrid surrogate and not scikit-learn.",
    misconception: "A small gap at one depth is not validation, and it is not a Pareto front.",
    predict: {
      question: "Which number is the original beam analysis?",
      options: [
        { id: "beam", label: "The beam stress", because: "Yes. peakStressMPa is the original analysis. The surrogate mean is the approximation." },
        { id: "mean", label: "The surrogate mean", because: "No. The mean approximates the beam. Where they differ, keep the beam number." },
      ],
    },
  }, state);
}

function optPareto(state, set) {
  const points = gridPoints();
  const kept = points.filter((point) => !point.dominated).length;
  const marks = points.map((point, index) => {
    const x = 50 + (index % 3) * 70;
    const y = 50 + Math.floor(index / 3) * 50;
    return `<circle cx="${x}" cy="${y}" r="8" fill="${point.dominated ? "#c5d2dc" : "#67e8f9"}"/>`;
  }).join("");
  return model({
    svg: svg(`${marks}<text x="270" y="80" fill="#67e8f9">not dominated ${kept}</text><text x="270" y="120" fill="#c5d2dc">of ${points.length}</text>`, "Nine teaching designs"),
    controls: [],
    rows: [["Designs", String(points.length)], ["Not dominated", String(kept)]],
    equation: "gridPoints marks a point dominated when another point is no worse in carbon and stress and better in one.",
    explain: "Cyan points are not dominated inside this set of nine. That set is not the global Pareto front. pymoo did not run.",
    assumptions: "Three breadths and three depths. The carbon factor is the course factor 1.55.",
    misconception: "Not dominated inside nine designs is not the global front of the diagrid study.",
    predict: {
      question: "What is the cyan set?",
      options: [
        { id: "local", label: "Not dominated inside these nine", because: "Yes. That is all gridPoints marks. pymoo did not run." },
        { id: "global", label: "The global Pareto front", because: "No. Nine teaching designs are not the global front." },
      ],
    },
  }, state);
}

function optRead(state, set) {
  const points = gridPoints();
  return model({
    svg: svg(`<text x="30" y="100" fill="#e7eef3">Read the study. Do not rerun it.</text>`, "A reading, not a campaign"),
    controls: [],
    rows: [["Classroom designs on this page", String(points.length)], ["pymoo", "not run"]],
    equation: "No research campaign is executed.",
    explain: "The diagrid search stays in its repository. This page can show the classroom section grid. It cannot claim that grid is the study.",
    assumptions: "A non-dominated classroom set is not the published search.",
    misconception: "Opening the lesson does not reproduce the 80-design campaign.",
    predict: {
      question: "Does this page rerun the research search?",
      options: [
        { id: "no", label: "No", because: "The classroom grid can be shown. pymoo is not run, and the diagrid campaign is not repeated." },
        { id: "yes", label: "Yes", because: "No. Opening the lesson does not reproduce that search." },
      ],
    },
  }, state);
}

function lcaUnit(state, set) {
  const area = state.area ?? STEEL_AREA_M2;
  const mass = steelMassKg(area);
  return model({
    svg: svg(`<rect x="80" y="60" width="280" height="90" fill="none" stroke="#e7eef3"/><text x="100" y="110" fill="#e7eef3">one 6 m steel member</text>`, "Functional unit"),
    controls: slider(set, "area", "Steel area", "m2", area, 0.002, 0.01, 0.0005),
    rows: [["Mass", `${num(mass, 2)} kg`]],
    equation: "steelMassKg. Density 7850 kg/m3. Span 6 m.",
    explain: "The functional unit on this picture is one member of this span, not a building and not a life-cycle total.",
    assumptions: "No transport, no replacement, no module D. Mass is not carbon.",
    misconception: "A kilogram of steel is not yet a carbon count.",
    predict: choice("If the area increases, the mass", "up", "Mass is density times area times span."),
  }, state);
}

function lcaBoundary(state, set) {
  const distance = state.distance ?? DISTANCE_KM;
  const parts = steelModules(STEEL_AREA_M2, distance);
  return model({
    svg: svg(`<rect x="70" y="50" width="300" height="120" fill="none" stroke="#e7eef3"/><text x="90" y="90" fill="#e7eef3">A1-A3 inside</text><text x="90" y="130" fill="#fdba74">A4 depends on distance</text>`, "System boundary for one member"),
    controls: slider(set, "distance", "Transport distance", "km", distance, 0, LONG_DISTANCE_KM, 20),
    rows: [["A1-A3", `${num(parts.a1a3, 2)} kg`], ["A4", `${num(parts.a4, 3)} kg`]],
    equation: "steelModules. The factors are the course teaching factors, not EPDs.",
    explain: "A1-A3 stays put when the distance changes. A4 moves. The sum of these two is still not a whole-building LCA.",
    assumptions: "One steel area, the course waste fraction, and the course transport factor.",
    misconception: "Drawing a larger box does not complete an LCA.",
    predict: choice("A longer trip changes A1-A3", "same", "A1-A3 is the product stage in this function. Distance is in A4."),
  }, state);
}

function lcaStages(state, set) {
  const parts = steelModules(STEEL_AREA_M2, DISTANCE_KM);
  const rows = [
    ["A1-A3", parts.a1a3],
    ["A4", parts.a4],
    ["A5", parts.a5],
    ["B", parts.b4],
    ["C", parts.cStage],
    ["D", parts.dStage],
  ];
  return model({
    svg: svg(rows.map(([name, value], index) => `<text x="40" y="${36 + index * 28}" fill="#e7eef3">${name} ${num(value, 2)}</text>`).join(""), "Life-cycle modules for one member"),
    controls: [],
    rows: rows.map(([name, value]) => [name, `${num(value, 3)} kg`]),
    equation: "steelModules at 80 km. A to C is their sum except D. D is reported separately.",
    explain: "Module D is not added into A to C by the function until folded is asked. This screening member is not a complete building LCA.",
    assumptions: "Course factors only. No EPD file is read.",
    misconception: "A negative module D does not erase the product stage.",
    predict: choice("Module D is already inside A1-A3", "same", "The function keeps D in its own field."),
  }, state);
}

function lcaMember(state, set) {
  const steel = steelResponse();
  const concrete = rcResponse();
  return model({
    svg: svg(`<text x="30" y="80" fill="#93c5fd">steel ${num(steel.stress, 1)} MPa</text><text x="30" y="120" fill="#fdba74">concrete ${num(concrete.concrete, 1)} MPa</text>`, "Two classroom members"),
    controls: [],
    rows: [
      ["Steel feasible", steel.feasible ? "yes" : "no"],
      ["Concrete feasible", concrete.feasible ? "yes" : "no"],
      ["Concrete volume", `${num(concrete.volume, 3)} m3`],
    ],
    equation: "steelResponse and rcResponse. Feasible means the course stress and deflection limits.",
    explain: "The two members are not functionally proven equivalent by sitting on the same page. Compare the limits the functions actually use.",
    assumptions: "Spans are both 6 m. Live load is the course 20 kN/m. Not a design-code check.",
    misconception: "A lower stress is not automatically a lower carbon count.",
    predict: choice("The two feasibility flags are the same kind of statement", "same", "Each flag is stress and deflection against the course limits. Neither is an LCA."),
  }, state);
}

function lcaDistance(state, set) {
  const distance = state.distance ?? DISTANCE_KM;
  const near = steelModules(STEEL_AREA_M2, distance);
  const far = steelModules(STEEL_AREA_M2, LONG_DISTANCE_KM);
  return model({
    svg: svg(`<text x="30" y="90" fill="#e7eef3">A4 at ${num(distance, 0)} km</text><text x="30" y="130" fill="#67e8f9">${num(near.a4, 3)} kg</text>`, "Transport term"),
    controls: slider(set, "distance", "Distance", "km", distance, 0, LONG_DISTANCE_KM, 20),
    rows: [["A4", `${num(near.a4, 3)} kg`], ["A4 at 800 km", `${num(far.a4, 3)} kg`], ["A1-A3", `${num(near.a1a3, 2)} kg`]],
    equation: "A4 from steelModules. A1-A3 does not read the distance.",
    explain: "This is a one-factor scenario on transport. It is not a Monte Carlo LCA and not a building study.",
    assumptions: "The transport factor stays at the course constant.",
    misconception: "Sensitivity of A4 is not uncertainty of the whole life cycle.",
    predict: choice("A longer distance increases A4", "up", "A4 is proportional to distance in this function."),
  }, state);
}

function lcaLimit(state, set) {
  const parts = steelModules(STEEL_AREA_M2, DISTANCE_KM);
  return model({
    svg: svg(`<text x="30" y="100" fill="#e7eef3">A1-A3 ${num(parts.a1a3, 1)} kg for one member</text><text x="30" y="140" fill="#fdba74">not a building LCA</text>`, "Screening limit"),
    controls: [],
    rows: [["A1-A3", `${num(parts.a1a3, 2)} kg`], ["Building LCA", "not this number"]],
    equation: "steelModules product stage only, shown beside the limit.",
    explain: "The studies on the research hub are not recomputed here. A screening member is not a complete building life-cycle assessment.",
    assumptions: "Course factor 2 kg per kg of steel in STEEL_FACTOR. Not an EPD.",
    misconception: "Publishing the member number as a building total would cross the boundary the function did not draw.",
    predict: {
      question: "What is this A1-A3 number?",
      options: [
        { id: "member", label: "One member, one stage", because: "Yes. steelModules gives the product stage of one member. It is not a building LCA." },
        { id: "building", label: "A complete building life-cycle total", because: "No. The boundary is one member and the product stage." },
      ],
    },
  }, state);
}

function reproFlow(state, set) {
  const load = state.load ?? DEFAULTS.load_N_per_m;
  const config = { ...DEFAULTS, load_N_per_m: load };
  const [reaction] = reactionsN(config.span_m, load);
  const stage = state.stage ?? 0;
  return model({
    svg: svg(FLOW.map((name, index) => `<text x="30" y="${28 + index * 26}" fill="${index === stage ? "#67e8f9" : "#c5d2dc"}">${index === stage ? "> " : ""}${name}</text>`).join(""), "Reproducibility workflow"),
    controls: [
      ...slider(set, "stage", "Stage", "", stage, 0, FLOW.length - 1, 1),
      ...slider(set, "load", "Uniform load", "N/m", load, 1000, 30000, 500),
    ],
    rows: [["Stage", FLOW[stage]], ["Left reaction", `${num(reaction / 1000, 3)} kN`]],
    equation: "reactionsN from the Course 14 module. The page does not run Git.",
    explain: `The highlighted stage is ${FLOW[stage]}. Changing the load changes the reaction. A commit would have to record that input. This page does not write a commit.`,
    assumptions: "Span, modulus, inertia, and depth stay at DEFAULTS. Self-weight is omitted.",
    misconception: "Stepping the list is not running the pipeline on another computer.",
    predict: choice("Raising the uniform load raises the reaction", "up", "Each reaction is load times span over 2."),
  }, state);
}

function reproConfig(state, set) {
  const load = state.load ?? DEFAULTS.load_N_per_m;
  const config = { ...DEFAULTS, load_N_per_m: load };
  return model({
    svg: svg(`<text x="30" y="70" fill="#e7eef3">span ${config.span_m} m</text><text x="30" y="110" fill="#67e8f9">load ${num(config.load_N_per_m, 0)} N/m</text><text x="30" y="150" fill="#c5d2dc">E ${num(config.elastic_modulus_Pa / 1e9, 0)} GPa</text>`, "Configuration separate from the formula"),
    controls: slider(set, "load", "Load input", "N/m", load, 1000, 30000, 500),
    rows: [["Configured load", `${num(config.load_N_per_m, 0)} N/m`], ["Modulus", `${num(config.elastic_modulus_Pa / 1e9, 0)} GPa`]],
    equation: "The load is an input. The modulus on this control stays at DEFAULTS.",
    explain: "The formula does not change when the input changes. The result does. An environment file is not drawn because this page does not install one.",
    assumptions: "One input is free. The others stay in the course default configuration.",
    misconception: "Editing a number in the browser is not a lockfile and not a container.",
    predict: choice("Changing the load changes the stored modulus", "same", "The modulus readout stays at 210 GPa."),
  }, state);
}

function reproSeed(state, set) {
  const seed = state.seed ?? DEFAULTS.seed;
  const row = samples({ ...DEFAULTS, seed, sample_count: 4 })[0];
  return model({
    svg: svg(`<text x="30" y="100" fill="#e7eef3">seed ${seed}</text><text x="30" y="140" fill="#67e8f9">first deflection ${num(row.midspan_deflection_down_m * 1000, 3)} mm</text>`, "One seeded sample"),
    controls: slider(set, "seed", "Seed", "", seed, 1, 30, 1),
    rows: [["First load factor", num(row.loadFactor, 4)], ["First deflection", `${num(row.midspan_deflection_down_m * 1000, 3)} mm`]],
    equation: "samples uses the course generator and the log-sigmas in DEFAULTS.",
    explain: "The same seed returns the same first row. A new seed is a different sample, not a different beam equation.",
    assumptions: "Four draws are requested. Only the first is shown. This is not a measured scatter.",
    misconception: "A seed is not a physical property of the beam.",
    predict: choice("A new seed keeps the closed-form equation", "same", "The equation stays. The first random factor changes."),
  }, state);
}

function reproMark(state, set) {
  const load = state.load ?? DEFAULTS.load_N_per_m;
  const mark = fingerprint(`load=${load}`);
  return model({
    svg: svg(`<text x="30" y="100" fill="#e7eef3">load=${num(load, 0)}</text><text x="30" y="140" fill="#67e8f9">${mark}</text>`, "Teaching fingerprint of the load string"),
    controls: slider(set, "load", "Load", "N/m", load, 1000, 30000, 500),
    rows: [["Fingerprint", mark]],
    equation: "A FNV-1a fingerprint of the text load=value. It is not SHA-256 and not a file hash.",
    explain: "Changing the input changes the fingerprint. A real archive would hash the bytes of the file, which this page does not write.",
    assumptions: "Only the load string is marked. The source file is not read.",
    misconception: "A matching fingerprint of one number is not provenance for a repository.",
    predict: choice("A different load string changes the fingerprint", "up", "The fingerprint reads the text of the load."),
  }, state);
}

function reproCompare(state, set) {
  const load = state.load ?? DEFAULTS.load_N_per_m;
  const config = { ...DEFAULTS, load_N_per_m: load };
  const closed = midspanDeflectionClosedM(config);
  const integrated = midspanDeflectionIntegratedM(config, 200);
  return model({
    svg: svg(`<text x="30" y="80" fill="#e7eef3">closed ${num(closed * 1000, 3)} mm</text><text x="30" y="120" fill="#93c5fd">integrated ${num(integrated * 1000, 3)} mm</text><text x="30" y="160" fill="#fdba74">gap ${num(Math.abs(closed - integrated) * 1000, 4)} mm</text>`, "Closed form beside a numerical integral"),
    controls: slider(set, "load", "Load", "N/m", load, 1000, 30000, 500),
    rows: [["Closed form", `${num(closed * 1000, 4)} mm`], ["Integral, 200 panels", `${num(integrated * 1000, 4)} mm`]],
    equation: "midspanDeflectionClosedM and midspanDeflectionIntegratedM.",
    explain: "The integral is a check on the closed form. Agreement is not a licence to drop the units or the sign.",
    assumptions: "Downward deflection. Self-weight omitted. Two hundred panels, not the module default of 800.",
    misconception: "A small gap is not experimental validation.",
    predict: choice("Both deflections rise when the load rises", "up", "Both formulas are proportional to the load."),
  }, state);
}

function reproManifest(state, set) {
  const load = state.load ?? DEFAULTS.load_N_per_m;
  const config = { ...DEFAULTS, load_N_per_m: load };
  const deflection = midspanDeflectionClosedM(config);
  return model({
    svg: svg(`<text x="30" y="50" fill="#e7eef3">span ${config.span_m} m</text><text x="30" y="90" fill="#e7eef3">load ${num(load, 0)} N/m</text><text x="30" y="130" fill="#e7eef3">seed ${config.seed}</text><text x="30" y="170" fill="#67e8f9">deflection ${num(deflection * 1000, 3)} mm</text>`, "A small manifest"),
    controls: slider(set, "load", "Load", "N/m", load, 1000, 30000, 500),
    rows: [
      ["Span", `${config.span_m} m`],
      ["Seed", String(config.seed)],
      ["Deflection", `${num(deflection * 1000, 4)} mm`],
    ],
    equation: "The manifest lists the inputs beside midspanDeflectionClosedM.",
    explain: "Another person needs the inputs, the function, and the limit. At 12000 N/m the closed form is 8/525 m. This page does not publish a paper and does not build a container.",
    assumptions: "Seed stays at the default. Only the load is varied. No archive is written.",
    misconception: "A manifest on a classroom beam is not a reproduction of a research repository.",
    predict: choice("Changing the load changes the seed", "same", "The seed stays on the default. The deflection changes."),
  }, state);
}

function fingerprint(text) {
  let hash = 2166136261;
  for (const char of text) {
    hash ^= char.codePointAt(0);
    hash = Math.imul(hash, 16777619);
  }
  return (hash >>> 0).toString(16).padStart(8, "0");
}

function model(fields, state) {
  return {
    ...fields,
    predict: fields.predict,
    check: fields.check || {
      prompt: "Which statement matches the figure?",
      options: [
        { id: "model", label: "The numbers come from the relation in the equation line.", because: "Yes. The figure and the readout use that relation." },
        { id: "solver", label: "The page has run an external solver or a full LCA.", because: "No. The assumptions line says what was not run." },
      ],
    },
  };
}

function choice(question, id, because) {
  return {
    question,
    options: [
      { id: "up", label: "Increases", because: id === "up" ? because : "Look again at the equation. That is not the direction." },
      { id: "down", label: "Decreases", because: id === "down" ? because : "Look again at the equation. That is not the direction." },
      { id: "same", label: "Stays the same", because: id === "same" ? because : "Look again at the equation. That quantity does change, or it does not stay fixed." },
    ],
  };
}

function slider(set, key, label, unit, value, min, max, step) {
  const apply = (raw) => {
    const next = Number(raw);
    if (!Number.isFinite(next) || next < min || next > max) {
      set({ invalid: `${label} stays between ${min} and ${max} ${unit}.`.trim() });
      return;
    }
    set({ [key]: next, invalid: "" });
  };
  return [el("label", {}, `${label}${unit ? ` (${unit})` : ""}`,
    el("input", {
      type: "range",
      min: String(min),
      max: String(max),
      step: String(step),
      value: String(value),
      "data-key": key,
      "data-initial": String(value),
      oninput: (event) => apply(event.target.value),
    }),
    el("input", {
      type: "number",
      min: String(min),
      max: String(max),
      step: String(step),
      value: String(value),
      "data-key": key,
      "data-initial": String(value),
      onchange: (event) => apply(event.target.value),
    }),
    el("output", {}, num(value, 4)),
  )];
}
