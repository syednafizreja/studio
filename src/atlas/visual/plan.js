/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   One plan per registry lesson. The scene calls that course's own functions. */

const shared = {
  fallback: "The same numbers are written beside the figure. The picture is not the only carrier.",
  status: "interactive",
};

function row(partial) {
  return { interaction: true, ...shared, ...partial };
}

export function sceneFor(courseId, lessonId) {
  const id = lessonId;
  if (courseId === "01") {
    if (id === "00") return "sag";
    if (id === "01") return "units";
    if (id <= "03") return "vector";
    if (id === "04") return "joint";
    return "joint-code";
  }
  if (courseId === "02") return "code-force";
  if (courseId === "03") {
    if (id <= "05") return "derivative";
    if (id <= "10") return "area";
    return "oscillator";
  }
  if (courseId === "04") {
    if (id <= "02") return "matrix";
    if (id <= "09") return "elimination";
    return "chain";
  }
  if (courseId === "05") {
    if (id <= "02") return "beam-support";
    if (id <= "04") return "truss";
    if (id <= "06") return "beam-diagram";
    if (id === "07") return "axial";
    if (id === "08") return "torsion";
    if (id === "09") return "bending";
    if (id === "10") return "deflection";
    if (id === "11") return "energy";
    if (id === "12") return "combined";
    return "beam-support";
  }
  if (courseId === "06") {
    if (id <= "04") return "rotate";
    if (id <= "10") return "curve";
    return "mesh-note";
  }
  if (courseId === "07") return "fem-bar";
  if (courseId === "08") return "pipeline";
  if (courseId === "09") return "oscillator-09";
  if (courseId === "10") return "shell-beam";
  if (courseId === "11") {
    if (id <= "05") return "elastic";
    if (id <= "09") return "plastic";
    if (id <= "14") return "return-map";
    return "identify";
  }
  if (courseId === "12") {
    if (id <= "03") return "opt-space";
    if (id <= "06" || id === "08") return "opt-slope";
    if (id === "07") return "opt-space";
    if (id <= "10" || id === "17") return "opt-mc";
    if (id <= "14") return "opt-gp";
    if (id <= "16" || id === "18") return "opt-pareto";
    return "opt-read";
  }
  if (courseId === "13") {
    if (id <= "02") return "lca-unit";
    if (id <= "05") return "lca-boundary";
    if (id <= "09") return "lca-stages";
    if (id <= "14") return "lca-member";
    if (id <= "18") return "lca-distance";
    return "lca-limit";
  }
  if (courseId === "14") {
    if (id <= "04") return "repro-flow";
    if (id <= "07") return "repro-config";
    if (id === "08") return "repro-seed";
    if (id === "09") return "repro-mark";
    if (id <= "12") return "repro-compare";
    return "repro-manifest";
  }
  if (courseId === "15") return "repro-beam";
  return "reading";
}

const copy = {
  sag: row({
    concept: "A sag is behaviour. A tension is a model.",
    form: "A line and one downward load.",
    inputs: "The load, in kilonewtons.",
    outputs: "The drawn sag.",
    equation: "None yet. The picture does not compute a tension.",
    action: "Increase the load and watch the line sag.",
    check: "The drawing is not a measurement of the cable force.",
  }),
  units: row({
    concept: "A quantity keeps its unit when it changes scale.",
    form: "A mass and its weight, with the unit named on both.",
    inputs: "Mass in kilograms.",
    outputs: "Weight in newtons.",
    equation: "W = m g, with g = 9.80665 m/s^2 from the course module.",
    action: "Change the mass and read the weight.",
    check: "The weight equals mass times g.",
  }),
  vector: row({
    concept: "A force has components on the stated axes.",
    form: "An arrow, its x component, and its y component.",
    inputs: "Magnitude in kilonewtons and angle from the positive x axis.",
    outputs: "Fx and Fy.",
    equation: "Fx = F cos theta, Fy = F sin theta.",
    action: "Turn the angle and watch both components.",
    check: "The components come from components2d.",
  }),
  joint: row({
    concept: "Two cable tensions balance a downward load.",
    form: "Two arrows, a load arrow, and the residual.",
    inputs: "Downward load in kilonewtons. Angles stay at the worked joint.",
    outputs: "Two tensions and the residual magnitude.",
    equation: "Sum Fx = 0 and sum Fy = 0.",
    action: "Change the load. Predict the tensions before the numbers open.",
    check: "The residual magnitude from twoCableJoint is at roundoff.",
  }),
  "joint-code": row({
    concept: "The program has to print the same joint the figure shows.",
    form: "The worked cable joint beside the value a script must match.",
    inputs: "None. The worked joint stays fixed so the program can be checked.",
    outputs: "Tension A and tension B.",
    equation: "The same sum Fx = 0 and sum Fy = 0 as the joint lesson.",
    action: "Read the figure, then compare it with the program output.",
    check: "The numbers are workedJoint, not a second formula.",
  }),
  "code-force": row({
    concept: "A name in a program is a force with a unit, not a bare number.",
    form: "Boxes for the name, the value, and the components.",
    inputs: "Force magnitude.",
    outputs: "Fx and Fy.",
    equation: "Fx = F cos theta, Fy = F sin theta.",
    action: "Change F and see which box changes.",
    check: "The page does not run Python. The boxes use components2d.",
  }),
  derivative: row({
    concept: "The derivative is the slope of the course motion polynomial.",
    form: "The curve s(t), a secant, and the derivative value.",
    inputs: "Time t in seconds.",
    outputs: "s, the exact slope, and a central difference.",
    equation: "s(t) from motion in maths.js. The slope is motionVelocity.",
    action: "Move t and compare the difference with the exact slope.",
    check: "The central difference uses centralDifference on motion.",
  }),
  area: row({
    concept: "Area under a curve is a sum of pieces.",
    form: "Rectangles under the motion curve and the Riemann sum.",
    inputs: "Number of pieces.",
    outputs: "A Riemann sum.",
    equation: "The sum is riemann on the course motion function.",
    action: "Add pieces and see the sum move.",
    check: "The sum is the calculated resultant, not a picture estimate.",
  }),
  oscillator: row({
    concept: "Mass and stiffness set the natural frequency.",
    form: "A mass on a spring and the frequency readout.",
    inputs: "Mass scale.",
    outputs: "Natural frequency in hertz.",
    equation: "omega = sqrt(k/m) from naturalFrequency.",
    action: "Increase the mass and predict the frequency.",
    check: "The frequency is naturalFrequency from maths.js.",
  }),
  matrix: row({
    concept: "A spring stiffness is a 2 by 2 matrix.",
    form: "The local spring matrix and the two forces it relates.",
    inputs: "Stiffness in newtons per metre.",
    outputs: "The four entries of springLocal.",
    equation: "k on the diagonal, minus k off the diagonal.",
    action: "Change k and read the matrix.",
    check: "The entries are springLocal.",
  }),
  elimination: row({
    concept: "A fixed-free spring chain is a linear system.",
    form: "Two springs, a fixed left end, and the tip load.",
    inputs: "Number of springs, from 1 to 4.",
    outputs: "Displacements of the free nodes.",
    equation: "The reduced system is solved by gaussianSolve inside classroomChain.",
    action: "Add a spring and watch the tip move.",
    check: "Two springs at the course stiffness and tip load move 0.1 m and 0.2 m.",
  }),
  chain: row({
    concept: "The same chain is the check for eigenvalues, sparse storage, and iteration.",
    form: "The classroom spring chain.",
    inputs: "Number of springs.",
    outputs: "Nodal displacements.",
    equation: "classroomChain.",
    action: "Change the chain and compare the tip with the two-spring case.",
    check: "The displacements are classroomChain, including the fixed zero.",
  }),
  "beam-support": row({
    concept: "A pin and a roller carry a point load.",
    form: "Beam, supports, load arrow, and two reactions.",
    inputs: "Load position along the 6 m span.",
    outputs: "Left and right reactions.",
    equation: "Sum Fy = 0 and sum M = 0, from beamReactions.",
    action: "Slide the load and predict which reaction grows.",
    check: "The two reactions add to the 12 kN load.",
  }),
  truss: row({
    concept: "A pin-jointed triangle carries the course apex load.",
    form: "The course truss outline and the member forces from truss().",
    inputs: "None. The course truss stays at its published size.",
    outputs: "The member forces the function returns.",
    equation: "Joint equilibrium inside truss().",
    action: "Read which member is in tension.",
    check: "The forces are the object returned by truss().",
  }),
  "beam-diagram": row({
    concept: "Shear and moment follow the same point load.",
    form: "The beam and the moment value at midspan.",
    inputs: "Load position.",
    outputs: "Reactions and the midspan moment.",
    equation: "V and M from shearPointN and momentPointNm.",
    action: "Move the load and watch the midspan moment.",
    check: "Moment at the load equals the left reaction times the position.",
  }),
  axial: row({
    concept: "Axial force, area, and length set stress and extension.",
    form: "A bar with an axial arrow.",
    inputs: "Axial force scale.",
    outputs: "Stress and extension from axialBar.",
    equation: "sigma = N/A and delta = N L / (A E).",
    action: "Increase the force and predict the stress.",
    check: "The pair is axialBar. It is not a yield stress.",
  }),
  torsion: row({
    concept: "Torque on a round shaft produces shear stress.",
    form: "A shaft and the shear stress at the surface.",
    inputs: "Torque scale.",
    outputs: "Shear stress from torsionShearPa.",
    equation: "tau = T r / J.",
    action: "Increase the torque.",
    check: "The stress is torsionShearPa at the course diameter.",
  }),
  bending: row({
    concept: "Bending stress grows with moment and with distance from the centre.",
    form: "A rectangle and the stress at the extreme fibre.",
    inputs: "Fraction of the depth.",
    outputs: "Bending stress from bendingStressPa.",
    equation: "sigma = M y / I.",
    action: "Move y from the centre to the edge.",
    check: "Stress at y = 0 is zero. Stress at the edge uses the course section.",
  }),
  deflection: row({
    concept: "The elastic curve is the course point-load deflection.",
    form: "The beam and a dashed downward curve.",
    inputs: "Load position.",
    outputs: "Downward displacement under the load.",
    equation: "deflectionDownM. This is not the Course 14 uniform-load beam.",
    action: "Move the load and read the displacement under it.",
    check: "The value is deflectionDownM at the load.",
  }),
  energy: row({
    concept: "Strain energy stores the work of the axial force.",
    form: "The same bar, with energy beside the extension.",
    inputs: "Force scale.",
    outputs: "Strain energy from barStrainEnergyJ.",
    equation: "U = N^2 L / (2 A E).",
    action: "Increase the force and predict the energy.",
    check: "The energy is barStrainEnergyJ.",
  }),
  combined: row({
    concept: "Axial stress and bending stress add at a fibre.",
    form: "A section with two stress contributions.",
    inputs: "Distance y from the centre.",
    outputs: "Combined stress from combinedStressPa.",
    equation: "sigma = N/A + M y / I, as combinedStressPa defines it.",
    action: "Move y and see the sign change.",
    check: "The number is combinedStressPa.",
  }),
  rotate: row({
    concept: "A point moves when the frame rotates.",
    form: "A point and its image after rotateXy.",
    inputs: "Angle in degrees.",
    outputs: "The rotated coordinates.",
    equation: "rotateXy. Up is +y.",
    action: "Rotate the point by 90 degrees and read the image.",
    check: "The image is rotateXy of (1, 0).",
  }),
  curve: row({
    concept: "A parabola height is a function of x, span, and rise.",
    form: "The parabola and a point on it.",
    inputs: "Position along the span.",
    outputs: "Height from parabolaHeight.",
    equation: "parabolaHeight. This is not the Course 06 shell surface and not ShellForm.",
    action: "Move x from the support toward midspan.",
    check: "The height is parabolaHeight.",
  }),
  "mesh-note": row({
    concept: "A mesh samples a shape. It is not an analysis.",
    form: "A row of nodes on the parabola.",
    inputs: "Number of segments.",
    outputs: "Node count and the midspan height.",
    equation: "The height is still parabolaHeight. No stiffness is formed.",
    action: "Refine the row and see that the height equation does not change.",
    check: "More nodes do not change the midspan height.",
  }),
  "fem-bar": row({
    concept: "A bar element has shape functions, a stiffness, and an assembled solution.",
    form: "Two nodes, the shape-function values, and the tip displacement.",
    inputs: "Number of equal bars, from 1 to 4.",
    outputs: "Shape values at mid-element and the tip displacement from assembleBar.",
    equation: "barShape and assembleBar. This is not CalculiX and not OpenSees.",
    action: "Add an element and compare the tip with one element.",
    check: "The displacement vector is assembleBar with no distributed load and the course tip force.",
  }),
  pipeline: row({
    concept: "A simulation is a sequence of checks, not a picture.",
    form: "The pipeline from geometry to verification, with one hand-check beam.",
    inputs: "Which stage is in view.",
    outputs: "The stage name and the Course 05 reactions as the hand check.",
    equation: "beamReactions for the hand check. The page does not run CalculiX or OpenSeesPy.",
    action: "Step through the pipeline.",
    check: "The hand-check reactions still add to the load.",
  }),
  "oscillator-09": row({
    concept: "Mass, stiffness, and damping set the oscillator.",
    form: "A mass, a spring, a damper, and a short free-response trace.",
    inputs: "Mass scale and damping ratio.",
    outputs: "Circular frequency and one displacement from freeResponse.",
    equation: "circularFrequency and freeResponse. This is not a ground-motion record.",
    action: "Increase mass, then increase damping.",
    check: "The frequency is circularFrequency. The trace point is freeResponse.",
  }),
  "shell-beam": row({
    concept: "An elementary beam tip is a check, not a shell capacity.",
    form: "A cantilever line and the tip displacement from beamTip.",
    inputs: "Thickness.",
    outputs: "Tip displacement.",
    equation: "beamTip in the shell course module. It is not ShellForm and not a design-code shell.",
    action: "Increase the thickness and predict the tip movement.",
    check: "The number is beamTip.",
  }),
  plastic: row({
    concept: "A trial stress outside the yield limit is returned to the limit.",
    form: "A stress-strain point before and after plasticUpdate.",
    inputs: "Strain.",
    outputs: "Trial stress, returned stress, and whether the step yielded.",
    equation: "plasticUpdate with the moduli passed in the scene. It is not a validated alloy.",
    action: "Increase the strain through yield.",
    check: "The returned state is plasticUpdate.",
  }),
  "return-map": row({
    concept: "The educational return map updates an internal variable. It is not the structural fuse.",
    form: "Strain in, stress and the internal variable out.",
    inputs: "Strain step.",
    outputs: "Stress and z from nitiUpdate.",
    equation: "nitiUpdate with nitiParams. The frame in the diagrid study does not call this function.",
    action: "Step the strain and read z.",
    check: "The pair is nitiUpdate. It is not an OpenSees material.",
  }),
  "design-check": row({
    concept: "A search result still has to match the original beam.",
    form: "The Course 05 point-load beam used as the model a search must call.",
    inputs: "Load position.",
    outputs: "Reactions.",
    equation: "beamReactions. The page does not run pymoo.",
    action: "Move the load. The reactions are the check, not a Pareto front.",
    check: "The reactions add to the load. A non-dominated set is not drawn.",
  }),
  boundary: row({
    concept: "A carbon count is only what the boundary includes.",
    form: "A box for the functional unit and a switch for one excluded flow.",
    inputs: "Whether the extra flow is inside the boundary.",
    outputs: "A count of included items. No emission factor is calculated here.",
    equation: "None. This page does not run OpenLCA. The factors in the course stay in the course.",
    action: "Move the extra flow outside the box.",
    check: "The count changes by one item. It is not a life-cycle total.",
  }),
  "repro-beam": row({
    concept: "The manuscript beam is the Course 14 closed form.",
    form: "The uniform-load beam, supports, and the four readouts.",
    inputs: "Uniform load.",
    outputs: "Reactions, midspan moment, stress, and deflection.",
    equation: "reactionsN, midspanMomentNm, midspanStressPa, and midspanDeflectionClosedM.",
    action: "Change the load. At 12000 N/m the deflection is 8/525 m.",
    check: "The four numbers are the Course 14 functions. Publication is not offered.",
  }),
  elastic: row({
    concept: "A classroom elastic line is not a calibrated material.",
    form: "Stress against strain, plus the shear modulus and a principal stress.",
    inputs: "Axial strain.",
    outputs: "Axial stress, shear modulus, and the major principal stress.",
    equation: "sigma = E epsilon. elasticModuli and principal2d.",
    action: "Increase the strain inside the elastic line.",
    check: "The stress is E times the strain. No yield surface is applied.",
  }),
  identify: row({
    concept: "Changing a classroom parameter is not an inverse identification.",
    form: "Two return-map stresses from two values of E.",
    inputs: "Strain.",
    outputs: "Stress and z for the course parameters, and stress for a larger E.",
    equation: "nitiUpdate twice.",
    action: "Compare the two stresses and read the limit.",
    check: "Neither column is a fit to a laboratory curve.",
  }),
  "opt-space": row({
    concept: "Breadth and depth are design variables with two classroom limits.",
    form: "A grid of feasible and infeasible sections, plus the current stress and carbon.",
    inputs: "Breadth and depth.",
    outputs: "Stress, carbon, and whether both limits are met.",
    equation: "response and feasible.",
    action: "Change the depth and see the stress move.",
    check: "Feasible means the course stress and deflection limits, not a code check.",
  }),
  "opt-slope": row({
    concept: "A central difference shows how stress moves with depth.",
    form: "The derivative of peak stress with respect to depth.",
    inputs: "Depth.",
    outputs: "The central difference and the stress.",
    equation: "Central difference of peakStressMPa.",
    action: "Move the depth and read the slope.",
    check: "The slope is negative for this bending formula.",
  }),
  "opt-mc": row({
    concept: "A seed changes the sample, not the section.",
    form: "Stress samples from a live-load draw.",
    inputs: "Seed.",
    outputs: "Mean stress and the share above 120 MPa.",
    equation: "monteCarloSeries.",
    action: "Change the seed.",
    check: "The section size stays fixed.",
  }),
  "opt-gp": row({
    concept: "The surrogate approximates the beam. The beam is the check.",
    form: "Surrogate mean, beam stress, and the absolute gap.",
    inputs: "Query depth.",
    outputs: "Mean, truth, and absolute error from teachingGp.",
    equation: "teachingGp against peakStressMPa.",
    action: "Move the query depth off a training point.",
    check: "Where the gap is not zero, keep the beam stress.",
  }),
  "opt-pareto": row({
    concept: "Not dominated inside nine designs is not the global front.",
    form: "Nine teaching designs, cyan if not dominated.",
    inputs: "None. The grid is fixed.",
    outputs: "The count of designs that gridPoints does not mark dominated.",
    equation: "gridPoints.",
    action: "Read the count and the limit.",
    check: "pymoo did not run.",
  }),
  "opt-read": row({
    concept: "Reading a study is not rerunning it.",
    form: "A sentence and a count of classroom designs.",
    inputs: "None.",
    outputs: "The classroom count and the statement that pymoo is not run.",
    equation: "None.",
    action: "Read the limit before treating a figure as the study.",
    check: "No research search is executed.",
  }),
  "lca-unit": row({
    concept: "The functional unit here is one member, and mass is not carbon.",
    form: "A labelled member and its steel mass.",
    inputs: "Steel area.",
    outputs: "Mass from steelMassKg.",
    equation: "steelMassKg.",
    action: "Change the area and read the mass.",
    check: "No carbon factor is applied in this picture.",
  }),
  "lca-boundary": row({
    concept: "Transport sits in A4. It does not rewrite A1-A3.",
    form: "A boundary with the product stage inside and the trip outside it.",
    inputs: "Transport distance.",
    outputs: "A1-A3 and A4 from steelModules.",
    equation: "steelModules.",
    action: "Lengthen the trip and see which term moves.",
    check: "A1-A3 stays constant.",
  }),
  "lca-stages": row({
    concept: "The modules are separate terms. D is not inside A1-A3.",
    form: "A list of A1-A3, A4, A5, B, C, and D.",
    inputs: "None. The course distance stays at 80 km.",
    outputs: "Each module from steelModules.",
    equation: "steelModules.",
    action: "Read D separately from A to C.",
    check: "The factors are teaching factors, not EPDs, and not a building LCA.",
  }),
  "lca-member": row({
    concept: "Two members can share a span without sharing an LCA.",
    form: "Steel and reinforced-concrete classroom responses.",
    inputs: "None. The course sections stay fixed.",
    outputs: "Feasibility flags and the concrete volume.",
    equation: "steelResponse and rcResponse.",
    action: "Compare the flags with the limits named in the equation.",
    check: "Feasible is not a carbon result.",
  }),
  "lca-distance": row({
    concept: "One scenario on transport is not a full uncertainty study.",
    form: "A4 at the chosen distance beside A4 at 800 km.",
    inputs: "Distance.",
    outputs: "A4 and A1-A3.",
    equation: "steelModules.",
    action: "Increase the distance.",
    check: "A4 rises. A1-A3 does not. Neither is a building LCA.",
  }),
  "lca-limit": row({
    concept: "A screening member is not a complete building LCA.",
    form: "The product-stage number with the limit written on the figure.",
    inputs: "None.",
    outputs: "A1-A3 for one steel member.",
    equation: "steelModules product stage.",
    action: "Read the limit before quoting the number.",
    check: "The readout says this is not a building LCA.",
  }),
  "repro-flow": row({
    concept: "A workflow is a sequence, and the reaction still follows the load.",
    form: "The named stages, with the reaction beside them.",
    inputs: "Stage and uniform load.",
    outputs: "The stage name and the left reaction.",
    equation: "reactionsN.",
    action: "Step the workflow and then change the load.",
    check: "The page does not write a commit or run Git.",
  }),
  "repro-config": row({
    concept: "The load is an input. The modulus is configuration.",
    form: "The configuration lines and the load control.",
    inputs: "Uniform load.",
    outputs: "The configured load and the modulus.",
    equation: "DEFAULTS, with only the load replaced.",
    action: "Change the load and watch the modulus stay.",
    check: "The modulus stays at 210 GPa.",
  }),
  "repro-seed": row({
    concept: "The seed changes the sample, not the beam equation.",
    form: "The first row of samples.",
    inputs: "Seed.",
    outputs: "The first load factor and the first deflection.",
    equation: "samples.",
    action: "Change the seed.",
    check: "The same seed repeats the same first row.",
  }),
  "repro-mark": row({
    concept: "A fingerprint of the input changes when the input text changes.",
    form: "The load string and a teaching fingerprint.",
    inputs: "Uniform load.",
    outputs: "An 8-digit fingerprint.",
    equation: "FNV-1a of the text. Not SHA-256.",
    action: "Change the load and read the new fingerprint.",
    check: "The page does not hash a file.",
  }),
  "repro-compare": row({
    concept: "The integral checks the closed form. It does not validate the beam.",
    form: "Closed deflection, integrated deflection, and the gap.",
    inputs: "Uniform load.",
    outputs: "Both deflections.",
    equation: "midspanDeflectionClosedM and midspanDeflectionIntegratedM.",
    action: "Raise the load and compare the two deflections.",
    check: "A small gap is not an experiment.",
  }),
  "repro-manifest": row({
    concept: "A manifest lists the inputs beside the result.",
    form: "Span, load, seed, and the closed-form deflection.",
    inputs: "Uniform load.",
    outputs: "Those four fields.",
    equation: "midspanDeflectionClosedM. At 12000 N/m the value is 8/525 m.",
    action: "Change the load and see the seed stay.",
    check: "No container and no paper are produced.",
  }),
  reading: row({
    concept: "A specialisation is a reading of a course and a record, not a new run.",
    form: "Three labelled doors: the classroom model, the research record, and what was not done.",
    inputs: "Which door is open.",
    outputs: "The sentence for that door.",
    equation: "None. The studies are not rerun.",
    action: "Open each door and read the limit.",
    check: "No new result is computed.",
    interaction: true,
  }),
};

export function visualPlan(courseId, lessonId) {
  const key = sceneFor(courseId, lessonId);
  const plan = copy[key];
  if (!plan) throw new Error(`No visual plan for ${courseId} ${lessonId}`);
  return { scene: key, ...plan };
}
