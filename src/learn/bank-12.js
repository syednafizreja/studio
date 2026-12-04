/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/12-engineering-optimisation/js/opt.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("What is the reference A1-A3 beam carbon, in kgCO2e?", "Mass times 1.55 for one 6 m beam.", "The snapshot carbon.", "A survey is not an objective.", () => values().carbon_kgco2e, 1e-2, 2, "kgCO2e"),
    choice("A table of stresses with no stated objective is which object?", "A decision needs f and a feasible set.", "A survey.", "The optimum.", "A safety proof.", "survey", [
      opt("survey", "Results without a decision rule.", "Name the objective before you rank them."),
      opt("optimum", "An optimum is a decision.", "This table has no rule."),
      opt("proof", "A table is not a proof.", "A proof would name the model and the limit."),
    ])),
  pair("01",
    numeric("What is the reference peak stress, in MPa?", "sigma = M y / I.", "The snapshot stress.", "120 MPa is the limit, not the stress.", () => values().stress_MPa, 1e-3, 3, "MPa"),
    choice("The 120 MPa classroom limit is which object?", "It can reject a section.", "A constraint.", "A design variable.", "A confirmed code allowable.", "constraint", [
      opt("constraint", "Write it as g at most 0.", "Breadth and depth are the variables."),
      opt("variable", "A variable is chosen, not required.", "The limit is a requirement."),
      opt("code", "The number was chosen for the classroom.", "No clause was confirmed."),
    ])),
  pair("02",
    numeric("What is the unit-interval coordinate of breadth 0.12 m?", "(0.12 - 0.08) / 0.16.", "0.25.", "Do not leave the answer in millimetres.", () => values().scaled_b, 1e-9, 4, "1"),
    choice("Which numbers enter the beam formula after scaling?", "Invert the map first.", "The physical metres.", "The unit-interval coordinates.", "Either.", "metres", [
      opt("metres", "The formula is written in metres.", "A unit coordinate is not a breadth."),
      opt("unit", "That skips the inverse map.", "Stress would be meaningless."),
      opt("either", "The substitution is not cosmetic.", "The units have to match the formula."),
    ])),
  pair("03",
    numeric("Where is the minimum of (x - 0.4)^2?", "Set the first derivative to zero.", "0.4.", "This coordinate is not a depth.", () => values().quadratic_minimizer, 1e-12, 2, "1"),
    numeric("Where does one gradient step from 0.1 with eta 0.2 land?", "x - eta f'(x).", "0.22.", "The minimum is still 0.4.", () => values().gradient_step_x, 1e-9, 4, "1")),
  pair("04",
    numeric("What is the central-difference depth slope at the reference section, in MPa per metre?", "Step 1e-4 m.", "The snapshot slope.", "The sign is negative.", () => values().finite_difference_MPa_per_m, 1e-3, 3, "MPa/m"),
    choice("The finite-difference step is which kind of choice?", "It controls truncation and roundoff.", "A numerical choice.", "A physical design variable.", "A free parameter with no consequence.", "numerical", [
      opt("numerical", "Too large and too small both fail.", "The beam depth is the physical variable."),
      opt("physical", "You would not fabricate the step.", "h is part of the approximation."),
      opt("free", "The gap depends on h.", "Report h with the slope."),
    ])),
  pair("05",
    numeric("What coordinate follows one gradient step from 0.1 with eta 0.2?", "The slope at 0.1 is -0.6.", "0.22.", "A decrease is not optimality.", () => values().gradient_step_x, 1e-9, 4, "1"),
    choice("A step that reduces f establishes which statement?", "The slope may still be nonzero.", "Descent, not optimality.", "The global minimum.", "A satisfied structural constraint.", "descent", [
      opt("descent", "The value fell.", "Check the remaining slope."),
      opt("optimal", "Optimality needs stationarity or a constraint argument.", "One iterate is not enough."),
      opt("feasible", "This quadratic had no constraint.", "Feasibility is a different test."),
    ])),
  pair("06",
    numeric("What is the multiplier at the bound in the worked example?", "2(x + 1) - lambda = 0 at x = 0.", "2.", "The multiplier is not a stress.", () => values().kkt_multiplier, 1e-12, 1, "1"),
    choice("An inactive inequality at a KKT point has which multiplier?", "A loose constraint does not push.", "Zero.", "Whatever the solver prints.", "Always 2.", "zero", [
      opt("zero", "Complementary slackness.", "A nonzero multiplier would be inconsistent."),
      opt("any", "The product with the constraint must be zero.", "A loose constraint has room."),
      opt("two", "Two belongs to the active example only.", "Do not reuse it."),
    ])),
  pair("07",
    numeric("How many runs are in the two-variable, two-level factorial?", "2 to the power 2.", "4.", "Corners do not fill the interior.", () => values().factorial_count, 1e-12, 0, "1"),
    choice("A Latin hypercube guarantees which property?", "Think about the margins.", "One point in each one-dimensional stratum.", "A maximum minimum distance.", "That the best sample point is optimal.", "margins", [
      opt("margins", "Each variable is stratified.", "Distance is a different criterion."),
      opt("distance", "The construction does not maximise separation.", "Report the seed anyway."),
      opt("optimum", "A sample is not an optimisation.", "The best of the sample can still be dominated."),
    ])),
  pair("08",
    numeric("What is the analytical depth slope of stress at the reference section, in MPa per metre?", "Differentiate the stress function.", "The snapshot slope.", "Negative means stress falls as depth grows here.", () => values().slope_MPa_per_m, 1e-3, 3, "MPa/m"),
    choice("A variance-based sensitivity percentage requires which extra object?", "Variance is taken under a distribution.", "A stated input distribution.", "Only the local derivative.", "Only a random seed.", "distribution", [
      opt("distribution", "Without it the percentage is undefined.", "The local slope is not that percentage."),
      opt("slope", "A slope is local.", "Do not promote one point to the whole box."),
      opt("seed", "A seed repeats a sample.", "It does not define a variance decomposition."),
    ])),
  pair("09",
    numeric("What is the reference self-weight, in N/m?", "rho g b d. It is not the random input.", "The snapshot self-weight.", "The live-load box is the uncertain input.", () => values().self_weight_N_per_m, 1e-3, 3, "N/m"),
    choice("Ignoring shear deflection is which uncertainty?", "The equation itself is the choice.", "Model-form uncertainty.", "Aleatory variability of depth.", "Measurement error.", "model", [
      opt("model", "A different beam theory is a different model.", "More load samples do not repair it."),
      opt("aleatory", "Aleatory scatter stays inside one equation.", "This is a missing term."),
      opt("measurement", "No deflection was measured.", "There is no coupon in this course."),
    ])),
  pair("10",
    numeric("What is the mean stress from 64 draws, seed 7, in MPa?", "Uniform live load, fixed section.", "The snapshot mean.", "The nominal stress is a different number.", () => values().mc_mean_MPa, 1e-4, 3, "MPa"),
    choice("The classroom exceedance is conditioned on which assumption?", "Name the box.", "The uniform live-load box and the fixed section.", "A measured site distribution.", "A code load combination.", "box", [
      opt("box", "The bounds were chosen.", "Repeatable is not the same as realistic."),
      opt("site", "No survey is in the course.", "Do not promote the histogram."),
      opt("code", "No combination was evaluated.", "120 MPa is a classroom limit."),
    ])),
  pair("11",
    numeric("What is the absolute error of the teaching GP at depth 0.36 m, in MPa?", "Beam truth minus the teaching mean.", "The snapshot error.", "The standard deviation is a different column.", () => values().gp_abs_error_MPa, 1e-4, 3, "MPa"),
    choice("A surrogate prediction is which object?", "The original model still has to be evaluated.", "A proposal to be checked.", "A solver result.", "A measurement.", "proposal", [
      opt("proposal", "Shortlisted designs return to the beam.", "A smooth curve is not the analysis."),
      opt("solver", "Here the solver is the beam formula or OpenSees.", "The surrogate did not run it."),
      opt("measurement", "No experiment was run.", "Do not use validation language."),
    ])),
  pair("12",
    numeric("What is the teaching GP standard deviation at depth 0.36 m, in MPa?", "Latent variance from the squared-exponential kernel.", "The snapshot standard deviation.", "It is not the absolute error.", () => values().gp_std_MPa, 1e-4, 3, "MPa"),
    choice("The predictive standard deviation is which object?", "It comes from the conditioned kernel.", "The process's own spread.", "A measured failure frequency.", "The same number as the absolute error.", "process", [
      opt("process", "Calibration is a separate measurement.", "The outside query is wider."),
      opt("frequency", "No repeated experiments produced it.", "Do not quote a percentage yet."),
      opt("error", "The error compares the mean with the beam.", "Keep the columns apart."),
    ])),
  pair("13",
    numeric("What is the grouped R2 when group 3 is held out?", "The test values sit near 430.", "The snapshot grouped score.", "The random split is the flattering one.", () => values().grouped_r2, 1e-6, 1, "1"),
    choice("Related geometries should be split so that the test set contains which rows?", "Siblings left in training leak.", "A whole group unseen in training.", "One random row from each group, with siblings left in training.", "Every row.", "group", [
      opt("group", "The held-out family is the real test.", "Report both scores."),
      opt("random", "That is how the flattering R2 appears.", "The random score is not the grouped score."),
      opt("all", "Then there is no training set.", "A split needs both sides."),
    ])),
  pair("14",
    numeric("What is the teaching UCB at the inside query, kappa 1.96, in MPa?", "Mean plus kappa times the standard deviation.", "The snapshot UCB.", "This query is not the false-safe example.", () => values().ucb_MPa, 1e-4, 3, "MPa"),
    choice("mu + 1.96 sigma, with no coverage study, is which object?", "The 20-row table misses 0.95.", "An arithmetic upper side, not yet a calibrated guarantee.", "A guaranteed 95 percent upper bound.", "Proof that false-safe calls cannot occur.", "arithmetic", [
      opt("arithmetic", "Coverage is extra evidence.", "A zero count would still not be zero risk."),
      opt("guarantee", "The classroom table is at 0.75.", "Do not use the diagrid label as a proof."),
      opt("zero", "The table has false-safe rows.", "Count them before you claim absence."),
    ])),
  pair("15",
    numeric("How many designs on the 3 by 3 grid are non-dominated?", "Minimise carbon and stress.", "The snapshot count.", "The grid is not the global front.", () => values().nondominated_count, 1e-12, 0, "1"),
    choice("A non-dominated set is the front of which collection?", "Dominance is relative.", "The set that was evaluated.", "Automatically the global Pareto front.", "Automatically every practical design.", "searched", [
      opt("searched", "Say which points were in the set.", "One grid is one set."),
      opt("global", "The continuous box was not enumerated.", "One seed does not finish the job either."),
      opt("feasible", "A forgotten constraint can delete the front.", "Feasible and non-dominated are different tests."),
    ])),
  pair("16",
    numeric("What population does the teaching NSGA-II use?", "The call sets pop_size.", "16.", "The diagrid run uses 60.", () => values().teaching_population, 1e-12, 0, "1"),
    choice("One NSGA-II seed establishes which statement?", "A finite stochastic run.", "The outcome of that run.", "The global Pareto front.", "That the design is safe to build.", "one-run", [
      opt("one-run", "Compare other seeds before you lean on it.", "Record the version."),
      opt("global", "The budget is finite.", "Agreement of seeds is still not a proof."),
      opt("safe", "The beam check is separate, and it is not a code check.", "A surrogate mean is not the design stress."),
    ])),
  pair("17",
    numeric("What is the exceedance fraction for 64 draws at the reference section?", "Count stresses above 120 MPa.", "The snapshot fraction.", "Alpha 0.1 is missed.", () => values().mc_exceedance, 1e-6, 4, "1"),
    choice("A deterministic pass and a chance-constraint miss can occur together because:", "Nominal load versus the box.", "They ask different questions.", "The stress formula has failed.", "The design is therefore reliable.", "different", [
      opt("different", "The nominal stress is below 120 MPa.", "The fraction is still above 0.1."),
      opt("bug", "Both calculations can be right.", "Do not discard the nominal check."),
      opt("safe", "The chance requirement was missed.", "A small sample can also pass by luck."),
    ])),
  pair("18",
    numeric("What is the reference beam carbon, in kgCO2e?", "State the boundary with the number.", "The snapshot carbon.", "A1-A3 for one beam is not whole life.", () => values().carbon_kgco2e, 1e-2, 2, "kgCO2e"),
    choice("A1-A3 steel for one beam is which carbon claim?", "Name the modules and the object.", "A result inside a stated boundary and functional unit.", "A whole-life result.", "The carbon of the building.", "boundary", [
      opt("boundary", "The functional unit is one 6 m beam.", "Repair and use are outside it."),
      opt("whole", "End of life is absent.", "Do not add the words life cycle."),
      opt("building", "The inventory is one beam.", "The diagrid intensity is a different unit."),
    ])),
  pair("19",
    numeric("How many diagrid Latin-hypercube designs does dataset.py name?", "The cited constant, not a rerun.", "80.", "The beam table has 32 rows.", () => values().dataset_rows, 1e-12, 0, "1"),
    choice("The diagrid frame analysis is which model?", "Read the element types.", "OpenSeesPy elastic beam-column members and a corotational truss fuse.", "The standalone niti_update function.", "The Gaussian process.", "opensees", [
      opt("opensees", "The solver meta names OpenSeesPy 3.8.0.0.", "niti_update is a constitutive record."),
      opt("niti", "The frame builder does not call it.", "It is not a fibre section either."),
      opt("gp", "The process proposes.", "Certification returns to OpenSees."),
    ])),
  pair("20",
    numeric("What is the reference beam deflection, in mm?", "The original model, not the surrogate.", "The snapshot deflection.", "L/250 is 24 mm.", () => values().deflection_mm, 1e-4, 3, "mm"),
    choice("After the search, which number do you design with?", "The candidate returns to the original model.", "The beam reanalysis.", "The surrogate mean alone.", "The lesson-complete mark.", "beam", [
      opt("beam", "Verification uses the beam formula.", "The surrogate only proposed the point."),
      opt("surrogate", "That number was the search guide.", "It is not the accepted stress."),
      opt("mark", "A browser mark is not an analysis.", "academy-course-12 is not a certificate."),
    ])),
];
