/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { udlAt } from "../../courses/07-finite-element-methods/js/fem.js";
import { snapshot } from "../../courses/07-finite-element-methods/js/fem.js";
import { BENCH, benchMidspanDownM } from "../../src/mechanics/bench-beam.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("How many nodes does the two-element classroom bar use?", "Count the ends and the shared middle.", "The bar is split once.", "A node is not a stress.", () => values().bar_nodes, 0, 0, "nodes"),
    choice("A Course 06 mesh is refined. What has been added?", "Geometry can be refined without a theory.", "A mesh has coordinates and connectivity.", "Refinement of geometry is not an analysis.", "The mesh is still geometry. Material, load, and support are still missing.", "geometry", [
      opt("geometry", "A finer geometric mesh. Not yet a finite element analysis.", "The mesh is an input."),
      opt("stress", "The stress in the shell.", "No material was assigned."),
      opt("exact", "An exact structural solution.", "No structural problem was posed."),
    ])),
  pair("01",
    numeric("For the uniform axial load of 20 kN/m, with a free end, what is u at 2 m, in metres?", "u(x) = (q/(EA)) (L x - x squared / 2).", "q L squared / (2 E A).", "The natural end force is zero.", () => values().distributed_tip_m, 1e-9, 4, "m"),
    choice("Which statement is natural on that bar?", "A natural condition states a force.", "N(L) = 0.", "u(0) = 0 fixes the displacement.", "The unloaded end.", "natural", [
      opt("natural", "N(L) = 0.", "It is a force statement."),
      opt("fixed", "u(0) = 0.", "That one is essential."),
      opt("initial", "An initial velocity.", "The problem is static."),
    ])),
  pair("02",
    numeric("What is the exact extension of the 40 kN bar, in metres?", "u(L) = P L / (E A).", "40000 times 2, divided by 1e8.", "The weak form agrees with this field.", () => values().bar_extension_m, 1e-12, 4, "m"),
    choice("What is the test function?", "It weights the residual.", "v vanishes at the fixed end.", "u is the unknown field.", "An arbitrary admissible virtual displacement.", "test", [
      opt("test", "The weight v.", "It is not an unknown."),
      opt("trial", "The unknown displacement.", "That is the trial function."),
      opt("stress", "The axial stress.", "Stress is recovered later."),
    ])),
  pair("03",
    numeric("What is N1 + N2 inside the linear element?", "Each weight is a linear function of x/L.", "The sum is identically 1.", "A rigid shift needs that sum.", () => values().shape_sum, 1e-12, 1, ""),
    choice("Neighbouring linear elements share", "Compatibility is the shared unknown.", "The slope may jump.", "Partition of unity is a different statement.", "The nodal value, not the slope.", "value", [
      opt("value", "The displacement at the shared node.", "The weak form allows a kink."),
      opt("slope", "The slope.", "Each element has its own slope."),
      opt("stress", "A stored nodal stress.", "Stress is recovered from the derivative."),
    ])),
  pair("04",
    numeric("What is EA/L for one 1 m element, in N/m?", "E is 200 GPa and A is 500 mm squared.", "1e8.", "This is not the Course 04 spring of 100 N/m.", () => values().ke_n_per_m, 1, 4, "N/m"),
    choice("One fixed-free element reproduces", "The free equation is (EA/L) u = P.", "That is P L / (E A).", "The load is not inside ke.", "The Course 05 extension.", "hand", [
      opt("hand", "delta = P L / (E A).", "The closed form and the element agree."),
      opt("zero", "Zero strain.", "The strain is P / (E A)."),
      opt("spring", "The Course 04 spring.", "That stiffness is 100 N/m."),
    ])),
  pair("05",
    numeric("What is the middle-node displacement of the two-element end-loaded bar, in metres?", "The tip is 0.0008 m. The field is linear.", "0.0004.", "Both elements add into the shared diagonal.", () => values().bar_u1_m, 1e-12, 4, "m"),
    choice("Why is the middle diagonal of K equal to 2k?", "Both elements touch that node.", "Each contributes k.", "Replacement would drop an element.", "The contributions add.", "add", [
      opt("add", "Each element adds k.", "Connectivity names the shared slot."),
      opt("modulus", "E was doubled.", "E was not doubled."),
      opt("support", "The support was already applied.", "Assembly happens before the support."),
    ])),
  pair("06",
    numeric("What is the support force on the fixed node, in newtons? Positive acts on the bar toward +x.", "It is the fixed row of K u - F.", "The value is -40000.", "No spring was added.", () => values().bar_reaction_n, 1e-2, 4, "N"),
    choice("The reduced stiffness is singular. What is the right response?", "A rigid mode remains.", "A spring would be a different structure.", "Setting u to zero is not the general solution.", "Stop. Do not add a spring.", "stop", [
      opt("stop", "Report the missing support.", "The pivot test is there to stop."),
      opt("spring", "Add a tiny diagonal spring.", "That hides the mode."),
      opt("zero", "Return a zero displacement.", "Zero is one vector in a larger null space."),
    ])),
  pair("07",
    numeric("What is the left rafter force, in newtons? Tension is positive.", "Course 05 joints give 7.5 kN compression.", "-7500.", "The element has no moment.", () => values().truss_rafter_n, 1e-2, 4, "N"),
    choice("Why is there no bending stiffness?", "The joints are pins.", "Only axial extension is a strain.", "A blank row is not a frame element.", "Rotation is not an unknown of this element.", "axial", [
      opt("axial", "The member is a pin-ended bar.", "Direction cosines rotate the axial stiffness."),
      opt("forgot", "The bending rows were omitted by mistake.", "They were never part of the theory."),
      opt("area", "The area is zero.", "The area is 500 mm squared."),
    ])),
  pair("08",
    numeric("What is the downward tip displacement of the 2 m cantilever, in metres?", "P L cubed / (3 E I).", "0.0048.", "Shear is not included.", () => values().cantilever_down_m, 1e-9, 4, "m"),
    choice("Where is shear deformation?", "Euler-Bernoulli keeps sections normal to the axis.", "Timoshenko is a different element.", "The truss does not carry it either.", "It is neglected. This is not a Timoshenko element.", "shear", [
      opt("shear", "Left out of the curvature integral.", "The 4 by 4 matrix is bending only."),
      opt("included", "Included in the given matrix.", "The matrix has no shear angle."),
      opt("shell", "Carried by the shell element.", "No shell element is coded."),
    ])),
  pair("09",
    numeric("What is the error of one-point Gauss on the integral of xi squared over [-1, 1]?", "The exact integral is 2/3. One point returns 0.", "2/3.", "The bar integrand is a different polynomial.", () => values().quadratic_one_point_error, 1e-9, 4, ""),
    choice("Why is one point exact for the linear bar?", "Look at the integrand.", "B is constant.", "One point misses xi squared.", "The integrand is constant.", "constant", [
      opt("constant", "A constant times the Jacobian and the weight returns the length.", "EA/L is recovered."),
      opt("always", "One point integrates every polynomial.", "It misses xi squared."),
      opt("refined", "The mesh was refined.", "Quadrature is inside one element."),
    ])),
  pair("10",
    numeric("What is plane-stress D11, in pascals?", "E / (1 - nu squared).", "200e9 / 0.91.", "This is not a shell stiffness.", () => values().plane_stress_d11_pa, 1e3, 4, "Pa"),
    choice("Plane stress sets which quantity to zero?", "The plate is free through the thickness.", "Plane strain is the other choice.", "Bending is a different theory.", "sigma_z.", "stress", [
      opt("stress", "The through-thickness stress.", "The in-plane D follows from that."),
      opt("strain", "epsilon_z.", "That is plane strain."),
      opt("shell", "The shell curvature.", "No shell curvature is in this matrix."),
    ])),
  pair("11",
    numeric("On the patch ux = 0.0004 x, what is sigma_x in pascals?", "It matches the bar stress P/A.", "80 MPa, in pascals.", "The strain is constant in the triangle.", () => values().patch_sigma_x_pa, 1, 4, "Pa"),
    choice("This triangle is", "Six in-plane degrees of freedom.", "ke = t A B transpose D B.", "A shell would bend.", "A plane-stress constant-strain triangle.", "triangle", [
      opt("triangle", "Not a shell and not a brick.", "There is no z displacement and no curvature."),
      opt("shell", "A thin shell.", "Bending stiffness was not derived."),
      opt("brick", "A general solid.", "The strain vector has three in-plane entries."),
    ])),
  pair("12",
    numeric("How many nodes are in the structured 2 by 1 strip?", "columns + 1 across, and two rows of nodes.", "3 times 2.", "This count is not a Gmsh count.", () => values().mesh_nodes, 0, 0, "nodes"),
    choice("Gmsh did not import. What is honest?", "The structured mesh still exists.", "A skipped run is not a generation.", "Do not borrow the structured count.", "Say Gmsh did not load, and invent no count.", "skip", [
      opt("skip", "Report the miss and keep the structured ids separate.", "The exercise prints one sentence."),
      opt("rename", "Call the 6 nodes a Gmsh mesh.", "They came from the formula, not from Gmsh."),
      opt("crash", "Fail the whole course.", "Gmsh is optional."),
    ])),
  pair("13",
    numeric("What is the recovered axial stress, in pascals?", "E times strain, or P/A.", "80 MPa, in pascals.", "The solver returned the displacement. Stress is afterwards.", () => values().bar_stress_pa, 1, 4, "Pa"),
    choice("Why are the modules split?", "A failure needs an address.", "B lives in the element, not in the mesh.", "The split does not create CalculiX.", "So a mesh error and a material error are different faults.", "split", [
      opt("split", "Each module has one job.", "Post-processing does not own the mesh."),
      opt("short", "Only to shorten the names.", "The formulas stay visible."),
      opt("commercial", "To become a production code.", "The package is educational."),
    ])),
  pair("14",
    numeric("What is the downward tip, in metres, of the plane-stress cantilever with 8 columns and 2 rows?", "The value comes from the triangle solve.", "It is far below 0.0048.", "Refinement changed the number. It did not change the theory.", () => values().cst_tip_8_down_m, 1e-8, 4, "m"),
    choice("Why is that tip still far from P L cubed / (3 E I)?", "Both numbers are computed.", "The beam formula is a different model.", "A contour does not close the gap.", "The continuum model keeps shear, Poisson effect, and a fully fixed edge.", "model", [
      opt("model", "Mesh error and model-form error are both present.", "More triangles do not create a beam theory."),
      opt("bug", "The triangle code failed the patch.", "The patch recovers 80 MPa."),
      opt("picture", "The plot is too coarse to see.", "The number is the check, not the picture."),
    ])),
  pair("15",
    numeric("On the beam with an extra pin under the load, what is the reaction at that pin, in newtons?", "Equilibrium still holds.", "The whole 12 kN.", "The tip displacement is zero.", () => values().wrong_load_node_n, 1e-2, 4, "N"),
    choice("A model translates freely. What is acceptable?", "The null space is real.", "A spring changes the structure.", "A plot needs a unique displacement.", "Add the missing support. Do not hide the mode.", "support", [
      opt("support", "Restrain the rigid mode properly.", "The solver is right to stop."),
      opt("spring", "Add a small diagonal stiffness.", "That is a different model."),
      opt("smooth", "Smooth the stress plot.", "There is no unique field to smooth."),
    ])),
  pair("16",
    numeric("What is the downward apex displacement of the king-post truss, in metres?", "Virtual work in Course 05 gives the same value.", "0.00057.", "The package is a teaching solver.", () => values().truss_apex_down_m, 1e-9, 5, "m"),
    choice("How should the package be described?", "Scope is part of the claim.", "CalculiX is a different program.", "The Course 06 shell was not analysed.", "An educational linear-elastic solver, not a replacement for CalculiX or OpenSeesPy.", "teach", [
      opt("teach", "Bar, truss, Euler-Bernoulli beam, and a plane-stress triangle.", "The label matches the code."),
      opt("replace", "A replacement for CalculiX.", "It does not have that scope."),
      opt("shell", "A shell analysis.", "No shell element was derived."),
    ])),
];

export const retrieval = [
  numeric(
    "The shared uniform beam is solved by the analytical formula, not by counting elements. What is the downward midspan deflection, in mm?",
    "Use 5 w L^4 / (384 EI) for this simple span and this section. The page does not run Python.",
    "Evaluate the closed form at midspan, then convert metres to millimetres.",
    "The midspan value is the analytical beam, not an element count.",
    () => benchMidspanDownM() * 1000,
    0.01,
    3,
    "mm",
    0,
    {
      id: "07:retrieve:midspan",
      title: "Analytical beam",
      level: "retrieve",
      tags: ["deflection", "verification"],
    },
  ),
  choice(
    "On this uniform beam, two or more equal elements make the midspan node match the analytical deflection, while the curve between the nodes still differs. What has been checked?",
    "The comparison is inside one mathematical model.",
    "A matching node is the Hermite value at that node. The cubic between the nodes is a different check.",
    "The check compares this beam element with the analytical quartic. It is not a laboratory test.",
    "A node can match while the field still has error. Neither result is a measurement.",
    "code",
    [
      opt("code", "This element against the analytical beam. A matching node is not a matching curve.", "Both live in the teaching model."),
      opt("lab", "A laboratory measurement of a built beam.", "No specimen was loaded."),
      opt("exact", "The whole displacement field is exact once the midspan node matches.", "The field between the nodes is still a cubic."),
    ],
    {
      id: "07:retrieve:convergence",
      title: "Verification",
      level: "retrieve",
      tags: ["convergence", "limits"],
    },
  ),
];

export const transfer = numeric(
  "Keep the shared 4 kN/m beam, the 6 m span, and the same section. One Euler-Bernoulli element does not reproduce the analytical midspan deflection. What downward displacement does that single element give at midspan, in mm? The midpoint of one element is not a node.",
  "The analytical value is the quartic. One cubic element matches the ends and misses the middle.",
  "Read the one-element midspan sample, not 5 w L^4 / (384 EI).",
  "One element interpolates a cubic through the two supports. Midspan is inside that cubic.",
  () => udlAt(1, BENCH.length_m / 2) * 1000,
  0.01,
  3,
  "mm",
  0,
  {
    id: "07:transfer:one-element",
    title: "Transfer",
    level: "transfer",
    tags: ["deflection", "transfer", "verification"],
    objective: "Separate the one-element midspan sample from the analytical quartic.",
    rubric: [
      "State the span, supports, section, modulus, and the 4 kN/m intensity, with units.",
      "Say that the exact deflection is a quartic and that one element is a cubic.",
      "Give the one-element downward displacement at midspan.",
      "Say why that number can differ from the analytical midspan even when the end nodes match.",
      "Say that neither number is a measurement of a built beam, and that more elements are not a general certificate of accuracy.",
    ],
    fault: (got) => {
      if (Math.abs(got - benchMidspanDownM() * 1000) < 0.05) return "That is the analytical midspan. One element does not reproduce it.";
      if (Math.abs(got - benchMidspanDownM(2500) * 1000) < 0.05) return "That is the analytical value at 2.5 kN/m. This question keeps 4 kN/m and asks for one element.";
      return null;
    },
  },
);
