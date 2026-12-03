/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/10-shell-mechanics/js/shell.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("What is sqrt(R t) for R = 4 m and t = 0.01 m, in metres?", "A length, not a load.", "0.2 m.", "The scale marks a boundary layer.", () => values().edge_zone_m, 1e-9, 4, "m"),
    choice("A fair render has no thickness and no load. What can you conclude?", "Equilibrium was not stated.", "Nothing structural.", "The shell is efficient.", "The shell has buckled.", "nothing", [
      opt("nothing", "The picture is not an analysis.", "No resultant was computed."),
      opt("efficient", "Fairness is not membrane equilibrium.", "That claim needs a load path."),
      opt("buckled", "No eigenvalue was computed.", "Buckling is a later check."),
    ])),
  pair("01",
    numeric("What is the cylinder mean curvature at R = 4 m, in 1/m?", "H = kappa_2 / 2 with this normal.", "-0.125 per metre.", "The magnitude 0.25 is not the mean.", () => values().cyl_mean_1_per_m, 1e-9, 4, "1/m"),
    choice("The teaching cylinder is which kind of surface?", "No residual was driven to zero.", "Parametric.", "Form-found.", "A ShellForm output.", "parametric", [
      opt("parametric", "It is a formula.", "Form-finding is a later lesson."),
      opt("found", "A formula does not solve q.", "That word needs a residual."),
      opt("shellform", "This map is not that repository.", "Keep the implementations separate."),
    ])),
  pair("02",
    numeric("What is G for the R = 4 m cylinder, in square metres?", "G = R squared.", "16.", "E is 1 and F is 0.", () => values().cyl_first_g_m2, 1e-9, 2, "m2"),
    choice("The normal is reversed. Which quantity changes sign?", "The second fundamental form follows n.", "kappa_phi.", "G.", "E.", "kappa", [
      opt("kappa", "kappa_phi changes sign.", "E and G are tangent products."),
      opt("metric", "G does not use the normal.", "The metric stays."),
      opt("both", "E is r_x · r_x.", "Only the second form flips."),
    ])),
  pair("03",
    numeric("What is D/C at t = 0.01 m, in square metres?", "t squared over 12.", "8.333e-6.", "E and nu cancel.", () => values().stiffness_ratio_m2, 1e-12, 4, "m2"),
    choice("A flat plate under lateral pressure in small-deflection theory carries the load by what?", "No curvature, no membrane balance.", "Bending.", "Membrane force alone.", "Neither.", "bending", [
      opt("bending", "The reference surface is flat.", "Membrane balance needs curvature or large deflection."),
      opt("membrane", "There is no curvature to use.", "That is the shell distinction."),
      opt("none", "The plate still has D.", "Thin does not mean zero stiffness."),
    ])),
  pair("04",
    numeric("What is the hoop resultant, in N/m?", "p R.", "200000.", "This is equilibrium, not CalculiX.", () => values().hoop_n_per_m, 1e-6, 4, "N/m"),
    choice("A short CalculiX cylinder missed the membrane displacement. What do you report?", "The idealisations differ.", "Do not quote it as the check.", "Adopt the plot.", "Call it an experiment.", "exclude", [
      opt("exclude", "The probe is not the closed vessel.", "An unmatched plot is not a new theory."),
      opt("adopt", "Do not replace equilibrium with a failed probe.", "The analytical cut still stands."),
      opt("experiment", "No measurement was made.", "Verification is not validation."),
    ])),
  pair("05",
    numeric("What is D for the teaching section, in N m?", "E t cubed over 12 (1 - nu squared).", "About 18315.", "nu is 0.3 in this section.", () => values().bending_stiffness_nm, 1e-2, 4, "N m"),
    choice("A form-found shape meets a fixed edge. What do you expect?", "The network did not enforce the rotation.", "A bending boundary layer.", "Zero moment everywhere.", "A solid model is required.", "layer", [
      opt("layer", "The edge is a different constraint.", "sqrt(R t) is the teaching length."),
      opt("zero", "Form-finding is not a support condition.", "Bending can still appear."),
      opt("solid", "Shell theory can still represent the layer.", "A solid is not required by the edge alone."),
    ])),
  pair("06",
    numeric("What is Poisson's ratio in the stiffness lesson?", "The isotropic section, not the cantilever.", "0.3.", "The cantilever deck uses 0.", () => values().poisson, 1e-12, 2, "1"),
    choice("Which material law is in this course?", "Constant E and nu.", "Linear isotropic elasticity.", "A NiTi return map.", "A cracked concrete shell.", "iso", [
      opt("iso", "E and nu are constant.", "The other two are named and excluded."),
      opt("niti", "That model is a different project.", "Do not import it here."),
      opt("rc", "No crack strain is defined.", "Reinforced concrete is out of scope."),
    ])),
  pair("07",
    numeric("What is the cable left-node z, in metres?", "Downward load, positive q.", "-0.5.", "The residual is zero.", () => values().cable_z_m, 1e-9, 4, "m"),
    choice("Which activity is form-finding here?", "Coordinates from equilibrium.", "Solving a network for a chosen q.", "Typing a crown formula.", "Smoothing a render.", "equilibrium", [
      opt("equilibrium", "The residual is the test.", "A formula is parametric."),
      opt("formula", "A formula prescribes the shape.", "No joint was balanced."),
      opt("render", "A picture has no residual.", "Smoothing can leave equilibrium."),
    ])),
  pair("08",
    numeric("What is the tripod free-node z, in metres?", "3 z = 3 when q = 1.", "1.", "x is 1 and y is 2/3.", () => values().tripod_z_m, 1e-9, 4, "m"),
    choice("Why is the force-density solve linear?", "q is data.", "q and the loads are prescribed.", "There is one free node.", "A shell element is linear.", "data", [
      opt("data", "q does not depend on the unknown length.", "The matrix is constant."),
      opt("short", "More nodes stay linear if q is data.", "Size is not the reason."),
      opt("shell", "This matrix has no shell stiffness.", "Do not borrow a finite element argument."),
    ])),
  pair("09",
    numeric("What is the solved cable residual, in newtons?", "The nodes that were solved.", "0.", "A later shift is a different residual.", () => values().cable_residual_n, 1e-9, 4, "N"),
    choice("You spline the network. Which claim survives?", "The residual belongs to the solved nodes.", "The original nodes were in equilibrium.", "The shell nodes inherit the residual.", "The buckling factor is 1.", "old", [
      opt("old", "State the node set.", "The spline is a new geometry."),
      opt("new", "Interpolation moves points.", "Recompute or stop claiming the old residual."),
      opt("buckle", "No eigenvalue was formed.", "Buckling is a different problem."),
    ])),
  pair("10",
    numeric("What is the crown normal z-component?", "phi = 0.", "1.", "The normal is a unit vector.", () => values().crown_normal_z, 1e-12, 1, "1"),
    choice("Gmsh is absent. Which mesh is valid?", "The loop you can run.", "The pure-Python grid.", "A guessed Gmsh count.", "An unwritten S8R deck.", "python", [
      opt("python", "Counts come from the grid function.", "Do not invent a Gmsh statistic."),
      opt("invent", "A missing program is not a number.", "Say Gmsh was not imported."),
      opt("s8r", "S8R connectivity is a different writer.", "The grid is quads in parameter space."),
    ])),
  pair("11",
    numeric("What is D/C, in square metres?", "t squared over 12.", "8.333e-6.", "A CST does not contain D.", () => values().stiffness_ratio_m2, 1e-12, 4, "m2"),
    choice("What does a CST on a vault still lack?", "No curvature change.", "Bending kinematics.", "Nodes.", "Young's modulus.", "bending", [
      opt("bending", "Membrane strain is not a moment.", "D is a different stiffness."),
      opt("nodes", "The mesh can have nodes.", "Topology is not kinematics."),
      opt("young", "E can be set and still not create bending.", "The missing term is kinematic."),
    ])),
  pair("12",
    numeric("What is the beam-formula tip, in metres?", "P L cubed over 3 E I, nu = 0.", "-0.001.", "The page does not run CalculiX.", () => values().cantilever_tip_m, 1e-9, 4, "m"),
    choice("The static laboratory draws the beam formula. What is it not?", "The browser has no solver.", "A CalculiX contour.", "A tip displacement.", "A value in metres.", "ccx", [
      opt("ccx", "The picture is the formula.", "Solver output lives in a .dat file."),
      opt("beam", "The formula is the point.", "Do not deny the analytical result."),
      opt("unit", "The unit is metres.", "Keep the unit in the sentence."),
    ])),
  pair("13",
    numeric("What is the analytical cantilever tip, in metres?", "Same beam formula.", "-0.001.", "Reactions must still sum to 10 N when the solver runs.", () => values().cantilever_tip_m, 1e-9, 4, "m"),
    choice("Reactions balance, and the tip is wrong. What do you know?", "Balance is necessary and not sufficient.", "The free body closes. The stiffness may be wrong.", "The shell is validated.", "The strip has buckled.", "balance", [
      opt("balance", "Check the tip as well.", "Validation needs an experiment."),
      opt("validated", "No measurement was made.", "Do not promote a balance check."),
      opt("buckled", "No eigenvalue was requested.", "A linear static step is not a mode."),
    ])),
  pair("14",
    numeric("What is the Navier plate N_cr, in N/m?", "4 pi squared D over a squared.", "About 7.230e5.", "Lambda is not this number unless the reference matches.", () => values().plate_ncr_n_per_m, 1e-2, 4, "N/m"),
    choice("Kg was built from tension. A positive lambda means what, in this convention?", "Lambda scales the reference.", "The critical sense matches that tension.", "The laboratory specimen collapsed.", "Lambda is Young's modulus.", "same", [
      opt("same", "State the reference before you rank it.", "Compression may be a negative factor."),
      opt("collapse", "No experiment is attached.", "An eigenvalue is not a test."),
      opt("young", "E sits inside K and D.", "Lambda is dimensionless on the reference load."),
    ])),
  pair("15",
    numeric("What is the Zoelly pressure, in pascals?", "Perfect complete thin sphere.", "About 6.052e6.", "Not a CalculiX factor.", () => values().zoelly_pa, 1e-2, 4, "Pa"),
    choice("A passed Scordelis roof licenses what?", "That roof and those supports.", "That numerical comparison.", "Every sphere.", "A site tank.", "roof", [
      opt("roof", "One benchmark does not travel.", "Say the element and the supports."),
      opt("sphere", "A sphere was not the model.", "Run a sphere check before that claim."),
      opt("tank", "No tank measurement is in the course.", "A site claim needs a site."),
    ])),
  pair("16",
    numeric("What is the perfect arch peak, in newtons?", "4000 samples, rise 0.2 m.", "About 2961.", "The 0.18 m peak is lower.", () => values().arch_peak_n, 1e-2, 4, "N"),
    choice("The 0.18 m arch is stress-free at its own length. What is it?", "A change of fabricated rise.", "A shallower stress-free geometry.", "A CalculiX eigenmode seed.", "A ShellForm factor.", "rise", [
      opt("rise", "The amplitude is the 0.02 m change of rise.", "Say the stress-free length."),
      opt("mode", "No shell mode was computed.", "Do not borrow an eigenvalue shape."),
      opt("shellform", "This arch is educational.", "ShellForm is a different solver."),
    ])),
  pair("17",
    numeric("What is the load after one Newton step from 0.01 m toward 1000 N?", "The first correction is not the target.", "About 988.93 N.", "Twelve steps land on 1000 N.", () => values().first_newton_load_n, 1e-2, 4, "N"),
    choice("The NLGEOM cantilever matches the linear tip. What may you conclude?", "The load is too small to show the effect.", "Geometric nonlinearity was not demonstrated.", "Geometric nonlinearity is confirmed.", "A limit point was traced.", "small", [
      opt("small", "The arch is the nonlinear example.", "A match to linear theory is not a nonlinear proof."),
      opt("proof", "The tip did not move off the beam formula.", "Do not rename the run."),
      opt("riks", "Riks was not used.", "Path following is not claimed."),
    ])),
  pair("18",
    numeric("What is the Scordelis normalisation target?", "Not 0.3086.", "0.3024.", "The reference is numerical.", () => values().scordelis_target, 1e-9, 4, "1"),
    choice("Both meshes lie near 0.3024. What is that check?", "The reference is another computation.", "Verification against a numerical target.", "Experimental validation.", "Validation of every shell.", "numerical", [
      opt("numerical", "No laboratory measurement is in the course.", "Keep the deep-shell quote out of the target."),
      opt("experiment", "Close to a paper is not a test.", "Validation needs a physical measurement."),
      opt("every", "One roof is one roof.", "The next geometry needs its own check."),
    ])),
  pair("19",
    numeric("What is the imperfect arch peak, in newtons?", "Stress-free rise 0.18 m.", "About 2174.", "It is below the 0.2 m peak.", () => values().arch_imperfect_peak_n, 1e-2, 4, "N"),
    choice("The project script prints the teaching set. What is it not?", "The repositories stay closed.", "A rerun of ShellForm or the ribs study.", "A tripod residual.", "A list of limitations.", "campaign", [
      opt("campaign", "The script does not launch those codes.", "Say solver: not launched."),
      opt("residual", "The residual is one printed line.", "Do not deny the analytical content."),
      opt("limit", "The limitation line is required.", "A report without a limit is not the project."),
    ])),
];
