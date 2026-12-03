/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/08-structural-simulation/js/sim.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const values = () => snapshot();

export const problems = [
  pair("00",
    numeric("What is the analytical extension of the 40 kN bar, in metres?", "u = P L / (E A).", "0.0008 m.", "A production solver is still this idealisation when the bar matches.", () => values().bar_extension_m, 1e-12, 4, "m"),
    choice("Both programs print 0.8 mm on this bar. What has been shown?", "Match the idealisation before the claim.", "The axial bar agrees with the closed form.", "A shell was not analysed.", "Agreement on this bar.", "hidden", [
      opt("hidden", "The axial idealisations agree with the closed form.", "A shell design was not run."),
      opt("shell", "The Course 06 shell is safe.", "That shell has no load here."),
      opt("code", "A code check has passed.", "No clause was evaluated."),
    ])),
  pair("01",
    numeric("What is the axial stress, in pascals?", "sigma = P / A.", "80 MPa.", "Equilibrium is part of the result.", () => values().bar_stress_pa, 1, 4, "Pa"),
    choice("Which statement is essential on this bar?", "Displacement is prescribed.", "u(0) = 0.", "Force is natural.", "The fixed end.", "essential", [
      opt("essential", "u(0) = 0.", "It prescribes displacement."),
      opt("natural", "N(L) = P.", "That one is natural."),
      opt("both", "Both are essential.", "A force statement is natural."),
    ])),
  pair("02",
    numeric("What is the hanger extension under 12 kN, in metres?", "P L / (E A) with the bar area.", "0.00024 m.", "The cantilever is a different theory.", () => values().hanger_m, 1e-12, 4, "m"),
    choice("Which pairing is honest?", "Name the element.", "CPS3 is not S4.", "B31 is not the Euler matrix.", "Keep the theories apart.", "shell", [
      opt("shell", "CPS3 is plane stress. S4 is a shell.", "Their degrees of freedom differ."),
      opt("same", "CPS3 and S4 are one element.", "A shell can bend."),
      opt("euler", "B31 is the Course 07 Euler beam.", "The teaching matrix omits shear."),
    ])),
  pair("03",
    numeric("What is Fy / E for the teaching steel?", "250 MPa over 200 GPa.", "0.00125.", "That is a material fact, not a support.", () => values().yield_strain, 1e-12, 5, ""),
    choice("The free stiffness is singular. What should you do?", "Find the physical support.", "Do not add a spring.", "The load may be legitimate.", "Refuse the patch.", "pivot", [
      opt("pivot", "Find the missing physical support.", "A spring is a different structure."),
      opt("spring", "Add a small spring.", "That hides a rigid mode."),
      opt("delete", "Delete the load.", "The support is the open question."),
    ])),
  pair("04",
    numeric("What reaction, in newtons, closes the 40 kN pull? Positive is +x.", "Equilibrium of the bar.", "-40000 N.", "A missing executable is not this number.", () => values().bar_reaction_n, 1e-2, 4, "N"),
    choice("ccx is not installed. What is an honest report?", "Label the source.", "Keep 0.8 mm analytical.", "Do not invent a solver line.", "Say the solver did not run.", "absent", [
      opt("absent", "Say the solver did not run.", "The closed form does not need ccx."),
      opt("copy", "Copy 0.8 mm and label it CalculiX.", "That hides the missing run."),
      opt("skip", "Skip the analytical check as well.", "The closed form stands on its own."),
    ])),
  pair("05",
    numeric("The analytical tip the bar deck is checked against, in metres.", "P L / (E A).", "0.0008 m.", "T3D2 still needs the transverse restraints.", () => values().bar_extension_m, 1e-12, 4, "m"),
    choice("The number 0.0025 under *SOLID SECTION in the patch is what?", "CPS3 uses a thickness.", "Metres of thickness.", "The truss uses an area.", "Read the element.", "thickness", [
      opt("thickness", "The plane-stress thickness in metres.", "T3D2 uses an area."),
      opt("area", "The cross-sectional area.", "That reading belongs to the truss."),
      opt("stress", "The stress in pascals.", "Stress is an output."),
    ])),
  pair("06",
    numeric("Rafter force in the plane truss, in newtons. Tension is positive.", "The shared truss solution.", "-7500 N.", "A frame on the same outline is a different model.", () => values().truss_rafter_n, 1e-2, 4, "N"),
    choice("Which comparison is an equivalent idealisation?", "Axial with axial.", "T3D2 against P L / (E A).", "Do not mix bending into that sentence.", "Name the theory.", "match", [
      opt("match", "T3D2 against the axial bar, after the transverse restraints.", "Both are axial."),
      opt("beam", "B31 against the Euler tip, with no comment.", "B31 is not that matrix."),
      opt("shell", "S4 against the CPS3 patch.", "One has bending."),
    ])),
  pair("07",
    numeric("Downward displacement under the 12 kN load, in metres.", "Two Euler elements.", "0.0064 m.", "The reactions are 8 kN and 4 kN.", () => values().beam_down_m, 1e-9, 4, "m"),
    choice("Why do the king-post members have no moment?", "The element is a truss.", "Rotation is not an unknown.", "The area is not zero.", "It is the theory.", "release", [
      opt("release", "The element is a pin-ended truss.", "Rotation is not an unknown."),
      opt("forgot", "The bending rows were left out by mistake.", "They were never in this element."),
      opt("area", "The area is zero.", "The area is 500 mm squared."),
    ])),
  pair("08",
    numeric("Cantilever tip deflection for 12 kN on 2 m, in metres.", "P L cubed over 3 E I.", "0.0048 m.", "Refining CPS3 does not create this.", () => values().cantilever_down_m, 1e-9, 4, "m"),
    choice("A plane-stress mesh is refined. What appears?", "The same theory, more closely.", "Not a shell.", "The Course 06 surface is still geometry.", "Bending was never in the element.", "plane", [
      opt("plane", "A better plane-stress approximation.", "No rotational degree of freedom was added."),
      opt("shell", "Shell bending moments.", "The element cannot form them."),
      opt("course06", "The Course 06 shell analysis.", "That surface is still only geometry."),
    ])),
  pair("09",
    numeric("Pinned weak-axis Euler load, in newtons.", "pi squared E I over L squared.", "About 1.028e6 N.", "A B31 factor is a separate result.", () => values().euler_pcr_n, 1, 6, "N"),
    choice("A factor of 500 on a 1000 N reference means what?", "The factor scales the reference load.", "500 kN for that discrete model.", "It is not a measured collapse.", "The element still matters.", "factor", [
      opt("factor", "500 kN for that discrete model.", "Lambda times the reference load."),
      opt("collapse", "The measured collapse load.", "No imperfect test was run."),
      opt("euler", "Exactly the Euler load, whatever the element was.", "The element has its own theory."),
    ])),
  pair("10",
    numeric("How many residual evaluations does the scalar Newton loop record?", "Count the residual list.", "5.", "The loop is not a CalculiX increment.", () => values().newton_steps, 0, 0, ""),
    choice("The NLGEOM bar finishes. What may you claim?", "Read the deck.", "One small truss, geometric nonlinearity.", "Not a shell proof.", "The material card is still elastic.", "shell", [
      opt("shell", "The axial bar ran with NLGEOM at small strain.", "No imperfection and no shell."),
      opt("capacity", "An imperfect shell capacity is known.", "Those ingredients are absent."),
      opt("plastic", "The steel yielded.", "The material is linear elastic."),
    ])),
  pair("11",
    numeric("Which stress, in pascals, is the bar check?", "P / A.", "80 MPa.", "A colour is not this number.", () => values().bar_stress_pa, 1, 4, "Pa"),
    choice("A contour is red at the tip. What do you know?", "Read the scale and the table.", "Nothing quantitative yet.", "80 MPa is below 250 MPa.", "Smoothness is interpolation.", "colour", [
      opt("colour", "Nothing, until the scale and the table are read.", "Colour is a legend."),
      opt("fail", "The bar has yielded.", "80 MPa is below the teaching yield."),
      opt("exact", "The picture is smooth, so the displacement is exact.", "Smoothness is the interpolation."),
    ])),
  pair("12",
    numeric("Teaching portal drift at the loaded eaves, in metres.", "The Euler assembler.", "The snapshot value.", "OpenSees is a separate execution.", () => values().frame_drift_m, 1e-9, 4, "m"),
    choice("OpenSeesPy does not import. What does the course do?", "Report the absence.", "Keep the Euler drift labelled as Euler.", "Do not copy it into an OpenSees table.", "The shell is a different model.", "import", [
      opt("import", "Say the library is absent.", "The Euler drift keeps its own name."),
      opt("copy", "Copy the drift into an OpenSees table.", "That would fake a run."),
      opt("calculix", "Use the shell displacement as that drift.", "The shell is a different model."),
    ])),
  pair("13",
    numeric("Euler cantilever tip, in metres.", "P L cubed over 3 E I.", "0.0048 m.", "Mass does not enter this static solve.", () => values().cantilever_down_m, 1e-9, 4, "m"),
    choice("You add mass and run only a static pattern. What changes?", "The static problem does not use M.", "Nothing in the displacement.", "Weight is a load, not a mass.", "E and I are unchanged.", "mass", [
      opt("mass", "Nothing. Mass waits for a dynamic analysis.", "The stiffness problem is unchanged."),
      opt("softer", "The frame becomes softer.", "E and I did not change."),
      opt("heavier", "The reactions grow by the weight.", "Mass is not automatically weight."),
    ])),
  pair("14",
    numeric("Stress at strain 0.002, in pascals.", "The kinematic rule with b = 0.02.", "253 MPa.", "The portal element is still elastic.", () => values().bilinear_peak_pa, 1, 4, "Pa"),
    choice("Which sentence is acceptable?", "Name the function that ran.", "Steel01 is not NiTi.", "The portal did not yield.", "Keep the probe in its element.", "niti", [
      opt("niti", "The probe used the bilinear rule. The portal stayed elastic.", "NiTi was not called."),
      opt("frame", "The portal yielded because the example exists.", "The portal element is elastic."),
      opt("same", "Steel01 is the NiTi model.", "They are different models."),
    ])),
  pair("15",
    numeric("Sum of the portal horizontal support forces, in newtons.", "Equilibrium of the discrete frame.", "-10000 N.", "A failed run is archived, not decorated.", () => values().frame_base_shear_n, 1e-4, 4, "N"),
    choice("The singular deck writes no displacement table. What do you archive?", "Keep the input and the log.", "Do not invent a displacement.", "A spring would be a new model.", "The empty table is the record.", "fail", [
      opt("fail", "The input and the log. No displacement.", "The failure is the result."),
      opt("zero", "A zero displacement, marked successful.", "Zero was not solved."),
      opt("spring", "A rerun with a spring, unmarked.", "Label a different model if you study it."),
    ])),
  pair("16",
    numeric("Period of the 1000 kg, 1e6 N/m oscillator, in seconds.", "2 pi sqrt(m/k).", "About 0.1987 s.", "This is not the portal.", () => values().period_s, 1e-9, 4, "s"),
    choice("ops.eigen returns 1000 for this oscillator. What is omega?", "The value is omega squared.", "sqrt(1000) rad/s.", "Hertz is a further division by 2 pi.", "Read the convention.", "square", [
      opt("square", "sqrt(1000), because the value is omega squared.", "Take the square root before you label the axis."),
      opt("same", "1000 rad/s.", "That skips the square root."),
      opt("hertz", "1000 Hz.", "Hertz would still need the square root and 2 pi."),
    ])),
  pair("17",
    numeric("Exact displacement at half a period under the 1000 N step, in metres.", "(F/k) (1 - cos omega t).", "0.002 m.", "The half-sine is a different excitation.", () => values().exact_half_m, 1e-12, 4, "m"),
    choice("The half-sine acceleration is what?", "It was written for the lesson.", "A teaching pulse.", "No record file is in the data folder.", "No code spectrum was applied.", "record", [
      opt("record", "A teaching pulse defined in this course.", "It is not a database record."),
      opt("peer", "A recorded earthquake.", "No record file is shipped."),
      opt("code", "A code design spectrum.", "No clause was applied."),
    ])),
  pair("18",
    numeric("Part A analytical stress, in pascals.", "P / A for the patch area.", "80 MPa.", "Part B is a frame, not this stress.", () => values().bar_stress_pa, 1, 4, "Pa"),
    choice("Why are the patch and the portal not one comparison table?", "The theories differ.", "Plane stress is not an Euler frame.", "The units can still match.", "Decimals need a theory column.", "same", [
      opt("same", "A plane-stress continuum and an Euler frame are different idealisations.", "Keep two tables."),
      opt("mesh", "The portal mesh is coarser.", "The portal is not a mesh of the patch."),
      opt("unit", "The units differ.", "Both can use newtons and metres."),
    ])),
];
