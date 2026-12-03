/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/07-finite-element-methods/js/fem.js";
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
    numeric("What is the condition number of the reduced 2 by 2 bar stiffness?", "It is the ratio of the two eigenvalues of K.", "Divide the larger eigenvalue by the smaller.", "These eigenvalues are not frequencies.", () => values().condition, 1e-3, 4, ""),
    choice("Those eigenvalues belong to which matrix?", "No mass was introduced.", "K phi = lambda phi.", "A frequency needs M as well.", "The stiffness K.", "k", [
      opt("k", "The reduced stiffness.", "Lambda has units of stiffness."),
      opt("mass", "A mass matrix.", "This course did not build M."),
      opt("euler", "The Euler buckling problem.", "No geometric stiffness was built."),
    ])),
  pair("02",
    numeric("What is the analytical extension of the 40 kN bar, in metres?", "u(L) = P L / (E A).", "40000 times 2, divided by 200e9 times 500e-6.", "The strong form gives this number before any matrix.", () => values().bar_extension_m, 1e-12, 4, "m"),
    choice("Which end condition is natural on this bar?", "A natural condition is a force.", "E A u'(L) = P.", "The fixed displacement is essential.", "The 40 kN at the pulled end.", "force", [
      opt("force", "The prescribed end force.", "It appears as a boundary term."),
      opt("fixed", "u(0) = 0.", "That one is essential."),
      opt("bothfixed", "Zero displacement at both ends.", "The pulled end is free to move."),
    ])),
  pair("03",
    numeric("What is the constant strain P / (E A)?", "Stress divided by E, or the extension divided by the length.", "0.0008 m over 2 m.", "The weak form uses this slope.", () => values().bar_strain, 1e-12, 4, ""),
    choice("After integration by parts, where is the 40 kN?", "The weight is zero at the fixed end.", "The boundary term at x = L is v(L) times the force.", "It is not a body force.", "In the boundary term at the pulled end.", "end", [
      opt("end", "The natural boundary term.", "That is the end force."),
      opt("body", "As a distributed load along the bar.", "The bar has no body force."),
      opt("deleted", "It disappears.", "The force is the reason the bar stretches."),
    ])),
  pair("04",
    numeric("What is the sum of the two linear shape functions at xi = 0?", "Each equals one half.", "1/2 + 1/2.", "The sum is 1 everywhere, not only at midspan.", () => values().shape_sum, 1e-12, 1, ""),
    choice("A rigid nodal shift produces no strain because", "Completeness includes a constant field.", "The derivative of a constant is zero.", "Partition of unity keeps the constant.", "The shape functions sum to 1.", "unity", [
      opt("unity", "They reproduce a constant displacement.", "Then the derivative is zero."),
      opt("kink", "The slope is forced to be continuous.", "A kink at a node is allowed."),
      opt("miss", "They miss the nodal values.", "Each function is 1 at its own node."),
    ])),
  pair("05",
    numeric("What is E A / L for one 1 m element, in N/m?", "E is 200 GPa and A is 500 mm squared.", "1e8.", "This is not the Course 04 spring of 100 N/m.", () => values().bar_k_n_per_m, 1, 4, "N/m"),
    choice("The two nodal forces on one element with no body load", "The element is in equilibrium.", "They sum to zero.", "A relative displacement produces force.", "Are equal and opposite.", "pair", [
      opt("pair", "They balance.", "k times a relative displacement gives opposite forces."),
      opt("zero", "Are both zero whenever the nodes differ.", "That would be a rigid element."),
      opt("same", "Point the same way.", "That would accelerate the element."),
    ])),
  pair("06",
    numeric("What is the middle-node displacement of the solved two-element bar, in metres?", "The end moves 0.8 mm. The middle is halfway on this bar.", "0.0004.", "Assembly made the system. The support made it solvable.", () => values().bar_u1_m, 1e-12, 4, "m"),
    choice("Why is the middle diagonal of K equal to 2k?", "Both elements touch that node.", "Each contributes k.", "Shared degrees of freedom accumulate.", "Both element stiffnesses add there.", "add", [
      opt("add", "The contributions add.", "Connectivity names the shared slot."),
      opt("modulus", "E was doubled.", "E was not doubled."),
      opt("error", "It should have stayed k.", "Overwriting would drop an element."),
    ])),
  pair("07",
    numeric("What is the support force on the fixed node, in newtons? Positive is a pull toward +x.", "K u at the fixed node, because the applied force there is zero.", "The value is -40000.", "It balances the +40000 N pull.", () => values().bar_reaction_n, 1e-4, 4, "N"),
    choice("A reaction of -40000 N means", "Read the sign as the force on the bar.", "The support pulls toward the left.", "It is not a second applied load.", "The support holds the bar against the pull.", "hold", [
      opt("hold", "The support force balances the applied pull.", "Sum of forces is zero."),
      opt("extra", "Another 40 kN was applied at the fixed end.", "The reaction is recovered, not applied."),
      opt("stress", "The stress is -40 kN.", "Kilonewtons are not pascals."),
    ])),
  pair("08",
    numeric("What is the error of one-point Gauss on the integral of xi squared over [-1, 1]?", "The exact integral is 2/3. One point returns 0.", "2/3.", "The bar stiffness is a different integrand and is exact.", () => values().quadratic_one_point_error, 1e-9, 4, ""),
    choice("Why is one Gauss point exact for the linear bar stiffness?", "Look at the integrand, not at the prestige of the rule.", "B is constant.", "A quadratic sample shows the limit of one point.", "The integrand is constant.", "constant", [
      opt("constant", "One point integrates a constant exactly.", "The Jacobian times the weight returns the length."),
      opt("always", "One point integrates every polynomial.", "It misses xi squared."),
      opt("refined", "The mesh was refined.", "Quadrature is inside one element."),
    ])),
  pair("09",
    numeric("What is the recovered axial stress, in pascals?", "E times strain, or N/A.", "80 MPa, written in pascals.", "Doubling E does not change this stress.", () => values().bar_stress_pa, 1, 4, "Pa"),
    choice("Doubling E on the fixed-force bar", "The force and the area stay.", "Extension is P L / (E A).", "Stress is N/A.", "Halves the extension and leaves the stress.", "half", [
      opt("half", "Displacement changes. N/A does not.", "The two quantities are different claims."),
      opt("both", "Halves the stress as well.", "The force is still 40 kN."),
      opt("none", "Changes nothing.", "Stiffness contains E."),
    ])),
  pair("10",
    numeric("What is the downward displacement under the 12 kN load from two beam elements, in metres?", "The hand formula is P a squared b squared over 3 E I L.", "6.4 mm.", "A node sits under the load.", () => values().beam_down_m, 1e-9, 4, "m"),
    choice("Why is that displacement exact for two elements?", "Each side of a point load is a cubic.", "The element is cubic Hermitian.", "One element is not the same claim.", "The exact curve is cubic on each side, and the load is at a node.", "cubic", [
      opt("cubic", "The element can hold the exact solution of this problem.", "Shear deformation is still omitted."),
      opt("any", "Every mesh of a beam is exact.", "One element misses the moment."),
      opt("shear", "Shear deformation was included.", "It was not."),
    ])),
  pair("11",
    numeric("What sagging moment, in N m, does one beam element recover at 2 m?", "The reactions can still be 8 kN and 4 kN.", "80000/9.", "The cubic cannot hold the shear jump inside the element.", () => values().one_element_moment_n_m, 1e-4, 4, "N m"),
    choice("The one-element reactions match the hand reactions. What follows?", "Resultants were preserved by the consistent load.", "The moment is a different check.", "8.889 kN m is not 16 kN m.", "Global equilibrium holds, and the local moment is still approximate.", "local", [
      opt("local", "The end forces can be right while the moment is wrong.", "Put a node at the load before trusting the moment."),
      opt("done", "The deflection is also exact.", "It is about 4.978 mm, not 6.4 mm."),
      opt("badforce", "The reactions must be wrong too.", "The consistent load preserved them."),
    ])),
  pair("12",
    numeric("What is the exact downward deflection at 1.5 m under the 4 kN/m load, in metres?", "Use v(x) = w x (L cubed - 2 L x squared + x cubed) / (24 E I).", "About 7.214 mm.", "Four equal elements match it because 1.5 m is then a node.", () => values().udl_quarter_exact_down_m, 1e-9, 4, "m"),
    choice("Four elements match that exact value. What has been shown?", "The comparator is the analytical beam.", "Shear was not added.", "No site measurement was made.", "The discrete model is approaching the beam theory that was posed.", "theory", [
      opt("theory", "Convergence to the posed analytical beam.", "Not a measurement."),
      opt("site", "The beam on site moves 7.214 mm.", "The site was not measured."),
      opt("shear", "Shear deformation is negligible for every beam.", "It was omitted, not tested."),
    ])),
  pair("13",
    numeric("In the wrong-support model, what is the upward reaction at the loaded node, in newtons?", "The load sits on the pin.", "12 kN.", "The tip displacement is zero.", () => values().wrong_load_node_n, 1e-4, 4, "N"),
    choice("Refinement leaves that model at zero displacement. Which reading is fair?", "The supports define the problem.", "Equilibrium can hold for the wrong structure.", "The Course 05 beam has 8 kN and 4 kN.", "Refinement confirms the problem that was posed, which is not the Course 05 beam.", "posed", [
      opt("posed", "Agreement supports the discrete problem you posed.", "It does not move the pin."),
      opt("repair", "A fine mesh moves the support back.", "The restraint is data."),
      opt("safe", "Zero displacement means the beam is safe.", "It means this model does not bend."),
    ])),
  pair("14",
    numeric("What force residual, in newtons, does a rigid shift of the two-element bar produce?", "A constant nodal vector has no strain.", "Zero.", "Algebra is not a site tolerance.", () => values().patch_rigid_n, 1e-9, 4, "N"),
    choice("A free residual of numerical zero means", "The solver met the equations it was given.", "It does not identify which structure those equations describe.", "Validation would need a measurement.", "The posed discrete equations were solved.", "algebra", [
      opt("algebra", "The algebra of the posed system closed.", "The wrong support can also close."),
      opt("safe", "The member is safe.", "Safety is not in the residual."),
      opt("measured", "The site deflection was measured.", "No measurement entered the residual."),
    ])),
  pair("15",
    numeric("What is plane-stress D11 = E / (1 - nu squared), in pascals, for nu = 0.30?", "E is 200 GPa.", "Divide by 0.91.", "This course does not code the plane element.", () => values().plane_stress_d11_pa, 1e3, 4, "Pa"),
    choice("The Course 06 shell mesh supplies which input item?", "The six items are geometry, material, loads, supports, analysis type, and output.", "A triangle list is geometry.", "The other five are still open.", "Geometry only.", "geometry", [
      opt("geometry", "The mesh. Not the material or the load.", "An analysis still needs the other items."),
      opt("all", "A complete analysis.", "E and the supports are missing."),
      opt("stress", "The shell stress.", "Stress is an output, and it was not computed."),
    ])),
  pair("16",
    numeric("What sagging moment, in N m, does the two-element beam recover at the load?", "This is the project check against Course 05.", "16 kN m.", "The one-element model does not give this value.", () => values().beam_moment_n_m, 1e-4, 4, "N m"),
    choice("The project report is evidence of what?", "The script calls the teaching solver.", "The shell was not given a material.", "No code clause was used.", "The classroom bar and the classroom beam.", "class", [
      opt("class", "Two textbook members checked against closed forms.", "The wrong support is included as a warning."),
      opt("shell", "An analysis of the educational shell.", "That mesh was not analysed."),
      opt("code", "A passed design-code check.", "No clause was applied."),
    ])),
];
