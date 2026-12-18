/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  LOAD_CASES_KN,
  SPRING_F1_N,
  SPRING_F2_N,
  SPRING_K1_N_PER_M,
  SPRING_K2_N_PER_M,
  STEEL_TIE,
  TIE_TABLE_ELONGATION_MM,
  TIE_TABLE_FORCE_KN,
  barReport,
  conditionNumberSymmetric2x2,
  linearInterpolate,
  stressesForLoadCases,
  twoSpringChain,
  vectorMagnitude,
  workedTie,
} from "../../courses/02-python-engineering/js/barbench.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;
const tie = () => workedTie();

export const problems = [
  pair(
    "00",
    choice(
      "You fix a mistake in a saved file and want that new version every time you ask. What should you run?",
      "A saved procedure is a file. The prompt forgets the session.",
      "Run the .py file with the python command.",
      "A script is the saved procedure. Running the file repeats the lines that are in the file now.",
      "Run the .py file. This page does not execute it. Python runs on your computer.",
      "script",
      [
        opt("memory", "The same lines, typed again at the prompt from memory.", "The interpreter prompt forgets the session when you close it."),
        opt("script", "The .py file, with the python command.", "A script keeps the edited lines."),
        opt("page", "This web page.", "This page displays the lesson. It does not execute your file."),
      ],
    ),
    choice(
      "A notebook was an exploration. You now trust one calculation. Where does that calculation live if the next person must rerun it?",
      "A notebook can explore. A .py file is the procedure this course reruns.",
      "Copy the calculation you trust into a .py file and run that file.",
      "The tested program is the .py file. The notebook is not a substitute for that file.",
      "Put the trusted calculation in a .py file and run that file.",
      "file",
      [
        opt("notebook", "Leave it only in the notebook.", "The lesson treats the notebook as exploration, not as the tested program."),
        opt("file", "Copy it into a .py file and run that file.", "That is the procedure another person can rerun."),
        opt("page", "Paste it into this web page.", "This page does not run Python."),
      ],
    ),
  ),
  pair(
    "01",
    numeric(
      `T1 is ${STEEL_TIE.length_m} m long, ${STEEL_TIE.width_mm} mm by ${STEEL_TIE.depth_mm} mm, and it carries ${STEEL_TIE.force_kN} kN. Young's modulus is ${STEEL_TIE.young_GPa} GPa. What is the axial stress in MPa?`,
      "Stress is force divided by area. Keep the units consistent before the division.",
      "Area is width times depth. Convert the force to newtons and the area to square metres, then convert the stress to MPa.",
      "The stress is the course bar report for T1.",
      () => tie().stress_mpa,
      0.01,
      2,
      "MPa",
    ),
    numeric(
      "A different rectangular bar is 16 mm by 32 mm. What is its cross-sectional area in mm²?",
      "Area in mm² is the product of the two millimetre dimensions. It is not T1's area.",
      "Multiply the two dimensions given in the question. Do not divide by 1 000 000 when the answer is in mm².",
      "The area is 16 mm times 32 mm, reported in mm².",
      () => 16 * 32,
      0.1,
      0,
      "mm2",
      0,
      {
        near: "Keep the product unstated. Dividing by 1 000 000 would report square metres.",
        fault: (got) => {
          if (Math.abs(got - (16 * 32) / 1e6) < 1e-8) return "That is the area in square metres. The question asks for square millimetres.";
          if (Math.abs(got - (16 + 32)) < 1e-6) return "A rectangular area is the product of the two sides, not their sum.";
          if (Math.abs(got - 800) < 0.1) return "800 mm2 is T1. This section is 16 mm by 32 mm.";
          return null;
        },
      },
    ),
  ),
  pair(
    "02",
    numeric(
      "Using T1's area, what is the axial stress in MPa under the 30 kN load case?",
      "The area stays at T1. Only the force changes.",
      "Stress is proportional to force while area and modulus stay fixed.",
      "The 30 kN case is the last entry in the course load-case list.",
      () => stressesForLoadCases(tie().area_m2, LOAD_CASES_KN)[5],
      0.01,
      2,
      "MPa",
    ),
    numeric(
      "A bar is 22 mm by 28 mm and it carries 11 kN. What is the axial stress in MPa? This page does not run Python.",
      "Stress is force divided by area. This section is not T1, and 11 kN is not one of the six printed load cases.",
      "Convert 11 kN to newtons and the millimetre section to square metres, divide, then convert pascals to MPa.",
      "The stress is force over area for 22 mm by 28 mm at 11 kN.",
      () => barReport({ name: "B22", material: "steel", length_m: 1, width_mm: 22, depth_mm: 28, force_kN: 11, young_GPa: 200 }).stress_mpa,
      0.01,
      2,
      "MPa",
      0,
      {
        near: "Keep the quotient unstated. A pascal result is a million times a megapascal result.",
        fault: (got) => {
          const report = barReport({ name: "B22", material: "steel", length_m: 1, width_mm: 22, depth_mm: 28, force_kN: 11, young_GPa: 200 });
          if (Math.abs(got - report.stress_pa) < 1) return "That magnitude is in pascals. Divide by 1 000 000 to report megapascals.";
          if (Math.abs(got - 31.25) < 0.02) return "31.25 MPa is T1 at 25 kN. This item uses a different section and a different force.";
          if (Math.abs(got - 6.25) < 0.02) return "6.25 MPa is the printed 5 kN case on T1. This item is not that case.";
          return null;
        },
      },
    ),
  ),
  pair(
    "03",
    numeric(
      "What is the magnitude of the vector (3, 4)?",
      "Magnitude is the square root of the sum of squares.",
      "sqrt(3² + 4²).",
      "The magnitude is the Euclidean length of (3, 4).",
      () => vectorMagnitude([3, 4]),
      0.001,
      1,
      "",
    ),
    numeric(
      "A steel bar is 1.8 m long, 15 mm by 30 mm, and it carries 18 kN. Young's modulus is 200 GPa. What is the elongation in mm? This page does not run the function for you.",
      "Elongation is FL / (EA). These inputs are not T1.",
      "Convert force, area, and modulus into consistent units, multiply strain by length, then convert metres to millimetres.",
      "The elongation is FL / (EA) for 1.8 m, 15 mm by 30 mm, 18 kN, and 200 GPa.",
      () => barReport({ name: "B18", material: "steel", length_m: 1.8, width_mm: 15, depth_mm: 30, force_kN: 18, young_GPa: 200 }).elongation_mm,
      0.001,
      3,
      "mm",
      0,
      {
        near: "Keep the elongation unstated. Reporting metres instead of millimetres moves the digits by a thousand.",
        fault: (got) => (Math.abs(got - 0.375) < 0.001 ? "0.375 mm is T1. This bar has a different length, section, and force." : null),
      },
    ),
  ),
  pair(
    "04",
    numeric(
      "What is T1's cross-sectional area in mm²?",
      "A missing width is not zero. T1's width and depth are both present.",
      "Multiply the two section dimensions in millimetres.",
      "The area is width times depth for T1.",
      () => tie().area_mm2,
      0.1,
      0,
      "mm2",
    ),
    numeric(
      "Take steel as 7850 kg/m³. What is the mass of T1 in kg?",
      "Mass is density times area times length. Area must be in square metres if density is per cubic metre.",
      "7850 times T1's area in m² times T1's length in m.",
      "The mass uses 7850 kg/m³ and T1's area and length.",
      () => 7850 * tie().area_m2 * tie().length_m,
      0.01,
      3,
      "kg",
    ),
  ),
  pair(
    "05",
    choice(
      "A section area is 0. What may the stress function return?",
      "Zero would be read as a real stress. The area is not a bar.",
      "The function should raise, and the message should say the stress is not reported as zero.",
      "An area of zero is not a bar. The function raises rather than returning 0.",
      "Raise, and say the stress is not reported as zero.",
      "raise",
      [
        opt("zero", "0.0, so the table can stay numeric.", "Zero would be read as a real stress."),
        opt("raise", "It should raise, with a reason.", "The failure stays visible at the call."),
        opt("none", "None, and the caller can ignore it.", "A quiet None still forces every caller to guess."),
      ],
    ),
    choice(
      "Two stresses differ by a rounding error near 1e-15. What is a sound comparison?",
      "Exact equality of binary floats is a brittle test.",
      "Compare the absolute difference with a stated tolerance.",
      "A stated absolute tolerance is the comparison. Bare equality is not.",
      "Use a stated tolerance. Do not demand exact binary equality.",
      "tol",
      [
        opt("equal", "Demand that the two floats are exactly equal.", "A difference at rounding scale fails a test that is really about the engineering value."),
        opt("tol", "Accept them when the absolute difference is within a stated tolerance.", "The tolerance is part of the check."),
        opt("round", "Round both to 0 decimal places, then compare.", "Rounding to a whole number can hide a real difference, or invent agreement."),
      ],
    ),
  ),
  pair(
    "06",
    numeric(
      "The course tie table lists forces 0, 10, 20, and 30 kN with elongations 0, 0.15, 0.30, and 0.45 mm. What elongation does linear interpolation give at 25 kN, in mm?",
      "25 kN sits between 20 and 30. This course does not extrapolate past the table.",
      "Interpolate between the 20 kN and 30 kN rows.",
      "The value is linear interpolation on the course tie table at 25 kN.",
      () => linearInterpolate([...TIE_TABLE_FORCE_KN], [...TIE_TABLE_ELONGATION_MM], 25),
      0.001,
      3,
      "mm",
    ),
    numeric(
      "The course tie table lists forces 0, 10, 20, and 30 kN with elongations 0, 0.15, 0.30, and 0.45 mm. What elongation does linear interpolation give at 15 kN, in mm?",
      "15 kN sits between 10 and 20. This course does not extrapolate, and it does not reuse the 25 kN row.",
      "Interpolate between the 10 kN and 20 kN rows.",
      "The value is linear interpolation on the course tie table at 15 kN.",
      () => linearInterpolate([...TIE_TABLE_FORCE_KN], [...TIE_TABLE_ELONGATION_MM], 15),
      0.001,
      3,
      "mm",
      0,
      {
        near: "Stay inside the 10 kN and 20 kN rows. Do not enter the elongation printed for 25 kN.",
        fault: (got) => (Math.abs(got - 0.375) < 0.001 ? "0.375 mm is the table at 25 kN. 15 kN lies between the 10 kN and 20 kN rows." : null),
      },
    ),
  ),
  pair(
    "07",
    numeric(
      "What is T1's axial stress in MPa? Use the JavaScript twin. This page does not run NumPy.",
      "NumPy would repeat the same force divided by the same area.",
      "Stress in MPa is the course bar report for T1.",
      "The stress is T1's course bar report.",
      () => tie().stress_mpa,
      0.01,
      2,
      "MPa",
    ),
    numeric(
      "Two springs have stiffness 150000 N/m and 250000 N/m. What is the condition number of the symmetric 2 by 2 stiffness they form? This page does not run NumPy.",
      "The condition number here is the ratio of the larger absolute eigenvalue to the smaller one. These are not the course spring pair.",
      "k11 is the sum of the stiffnesses, k22 is the second stiffness, and k12 is the negative of the second stiffness.",
      "The condition number is the eigenvalue ratio for 150000 N/m and 250000 N/m.",
      () => {
        const chain = twoSpringChain(150000, 250000, 1, 1);
        return conditionNumberSymmetric2x2(chain.k11, chain.k12, chain.k22);
      },
      0.02,
      2,
      "",
      0,
      {
        near: "Keep the ratio unstated. Dividing the two given stiffnesses by each other is not the condition number of the assembled matrix.",
        fault: (got) => (Math.abs(got - 150000 / 250000) < 0.02 ? "That is a ratio of the two spring stiffnesses. Assemble the 2 by 2 matrix before the eigenvalue ratio." : null),
      },
    ),
  ),
  pair(
    "08",
    choice(
      "You want to say whether 37.5 MPa is close to the 250 MPa classroom limit. Which axis is the honest first picture?",
      "An axis that starts at zero can show the limit on the same picture.",
      "Put 0 and 250 on the first axis. A zoom can follow, and it has to be labelled as a zoom.",
      "The first axis runs from 0 and can show 250 MPa. A zoom is a second picture.",
      "Start at zero and include the 250 MPa limit. Label any later zoom as a zoom.",
      "zero",
      [
        opt("zoom", "The axis from 30 MPa to 40 MPa.", "That axis makes the six cases look dramatic and hides the distance to 250."),
        opt("zero", "An axis from 0 that can also show 250.", "Zero and the limit on one axis show the fraction."),
      ],
    ),
    choice(
      "A zoomed axis is useful after the full axis. How should it be identified?",
      "A zoom changes the impression. The caption has to say so.",
      "Call it a zoom. Do not present it as the only axis.",
      "A zoom is a second figure with a caption that says it is a zoom.",
      "Label the zoom as a zoom, after the axis that includes zero and the limit.",
      "label",
      [
        opt("only", "Replace the full axis and leave the zoom unlabelled.", "The reader then sees drama without the limit."),
        opt("label", "Keep the full axis, and caption the second figure as a zoom.", "Both pictures stay available, and the zoom is named."),
      ],
    ),
  ),
  pair(
    "09",
    numeric(
      `Springs of ${SPRING_K1_N_PER_M} N/m and ${SPRING_K2_N_PER_M} N/m carry ${SPRING_F1_N} N and ${SPRING_F2_N} N in the course chain. What is the first displacement u1 in mm?`,
      "u1 = (F1 + F2) / k1 for this teaching chain. This page uses the JavaScript twin.",
      "Add the two forces and divide by the first stiffness, then convert metres to millimetres.",
      "u1 is the course two-spring chain.",
      () => twoSpringChain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N).u1_mm,
      0.001,
      3,
      "mm",
    ),
    numeric(
      "A different chain uses 120000 N/m, 180000 N/m, 360 N, and 240 N. What is u2 in mm? This page does not call SciPy.",
      "u1 = (F1 + F2) / k1, and u2 = u1 + F2 / k2. These are not the course forces.",
      "Add the two forces, divide by the first stiffness, then add the second force divided by the second stiffness. Convert metres to millimetres.",
      "u2 is the second displacement of the chain with those four inputs.",
      () => twoSpringChain(120000, 180000, 360, 240).u2_mm,
      0.001,
      3,
      "mm",
      0,
      {
        near: "Keep u2 unstated. The course chain's 9.5 mm belongs to different stiffnesses and forces.",
        fault: (got) => {
          const chain = twoSpringChain(120000, 180000, 360, 240);
          if (Math.abs(got - chain.u1_mm) <= 0.001) return "That is u1 for this chain. u2 adds the extension of the second spring.";
          if (Math.abs(got - 9.5) <= 0.001) return "9.5 mm is the course chain. This item uses different stiffnesses and forces.";
          return null;
        },
      },
    ),
  ),
  pair(
    "10",
    choice(
      "A bar row is missing its force. What should the mean of the complete rows do with that row?",
      "An empty cell is not a zero force.",
      "Leave the incomplete row out of the mean.",
      "The incomplete row stays out. Filling it with zero would invent a load case.",
      "Leave the missing row out of the mean.",
      "leave",
      [
        opt("zero", "Treat the missing force as 0 kN and include the row.", "Zero is a real load case. A blank cell is not that load case."),
        opt("leave", "Leave the row out.", "The mean is then a mean of complete rows."),
        opt("fill", "Fill the force from the neighbouring row.", "That invents a measurement the file does not contain."),
      ],
    ),
    numeric(
      "One complete steel row is 26 mm by 26 mm and carries 13 kN. What is that row's axial stress in MPa? Leave any blank row out of a mean, but this question asks for this one row.",
      "A blank force is not zero. This row is complete, and it is not one of the three printed steel stresses.",
      "Divide this row's force by this row's area and convert to MPa. Do not average it with 31.25, 100, and 120.",
      "The stress is force over area for 26 mm by 26 mm at 13 kN.",
      () => barReport({ name: "B26", material: "steel", length_m: 1, width_mm: 26, depth_mm: 26, force_kN: 13, young_GPa: 200 }).stress_mpa,
      0.01,
      2,
      "MPa",
      0,
      {
        near: "Report this row alone. The printed mean of three stresses is a different question.",
        fault: (got) => (Math.abs(got - 83.75) < 0.02 ? "83.75 MPa is the mean of the three printed steel stresses. This item is one different bar." : null),
      },
    ),
  ),
  pair(
    "11",
    choice(
      "A test locks a stress for T1. What does a passing test establish?",
      "The test checks the implementation against the value the test names.",
      "A passing test is not a statement that the bar is safe.",
      "The passing test says this implementation matches the locked calculation. It does not validate the bar as a physical member.",
      "A passing test checks the calculation that the test names. It is not a safety proof.",
      "calc",
      [
        opt("safe", "The bar is safe to use on site.", "The test does not know the site, the connection, or a code check."),
        opt("calc", "This implementation matches the locked calculation.", "That is the claim the test can make."),
        opt("measure", "T1 was measured in a laboratory.", "The classroom bar is a teaching input, not a test coupon."),
      ],
    ),
    numeric(
      "A test is about to lock a different bar: 19 mm by 27 mm, carrying 8 kN. What stress, in MPa, should that assertion expect? This page does not run pytest.",
      "The assertion locks force over area for these inputs. It does not lock T1, and it does not prove the bar is safe.",
      "Convert 8 kN and the 19 mm by 27 mm section into a stress in MPa.",
      "The locked stress is force over area for 19 mm by 27 mm at 8 kN.",
      () => barReport({ name: "B19", material: "steel", length_m: 1, width_mm: 19, depth_mm: 27, force_kN: 8, young_GPa: 200 }).stress_mpa,
      0.01,
      2,
      "MPa",
      0,
      {
        near: "Keep the stress unstated. Copying the printed T1 stress would lock the wrong bar.",
        fault: (got) => (Math.abs(got - 31.25) < 0.02 ? "31.25 MPa is the locked T1 stress. This item is a different section and force." : null),
      },
    ),
  ),
  pair(
    "12",
    choice(
      "You fixed the mean so an incomplete row is excluded. Which file must be in the commit for the fix to be reproducible?",
      "The next person clones the repository, not your desktop.",
      "Commit the test and the function that compute the mean from complete rows.",
      "The test and the function are the record. A generated file can be rebuilt when the instructions say how.",
      "Commit the test and the function. Leave a filled copy of the input table out of the commit.",
      "test",
      [
        opt("scratch", "Only the plot saved on the desktop.", "A desktop file is not in the clone."),
        opt("test", "The test and the function that compute the mean from complete rows.", "Those files are what the next run executes."),
        opt("filled", "A copy of the input table in which the blank was filled with zero.", "That copy is a different dataset."),
      ],
    ),
    choice(
      "A classmate clones the repository and installs the requirements. Which outcome reproduces the calculation?",
      "Reproduction runs the tests and the study again.",
      "pytest passes, and a new run reports T1's stress.",
      "A new run that passes the tests is a reproduction. A pasted screenshot is not.",
      "The classmate reruns the tests and the study script.",
      "rerun",
      [
        opt("rerun", "pytest passes, and a new run of the study script reports T1's stress.", "Same inputs, same tests, a new run."),
        opt("screenshot", "They paste your screenshot into their report.", "A screenshot can be copied without the code."),
        opt("memory", "They remember the number from the lesson.", "A remembered number without the file and the command is not a reproduction."),
      ],
    ),
  ),
  pair(
    "13",
    numeric(
      "The project bar is T1. What is its axial stress in MPa?",
      "Start from T1's force and area. Do not borrow the cable-joint tensions from Course 01.",
      "Force over area, in MPa.",
      "The stress is T1's course bar report.",
      () => tie().stress_mpa,
      0.01,
      2,
      "MPa",
    ),
    numeric(
      "A steel bar is 1.7 m long, 25 mm by 20 mm, and it carries 9 kN. Young's modulus is 200 GPa. What is the elongation in mm?",
      "Use FL / (EA) on these inputs. Do not reuse T1's elongation or the force that produces 0.50 mm in T1.",
      "Convert force, area, and modulus, multiply strain by 1.7 m, then convert the change of length to millimetres.",
      "The elongation is FL / (EA) for 1.7 m, 25 mm by 20 mm, 9 kN, and 200 GPa.",
      () => barReport({ name: "B17", material: "steel", length_m: 1.7, width_mm: 25, depth_mm: 20, force_kN: 9, young_GPa: 200 }).elongation_mm,
      0.001,
      3,
      "mm",
      0,
      {
        near: "Keep the elongation unstated. 0.375 mm and 33.333 kN are T1 results.",
        fault: (got) => {
          if (Math.abs(got - 0.375) < 0.001) return "0.375 mm is T1. This bar has different inputs.";
          if (Math.abs(got - 33.333) < 0.02) return "33.333 kN is the force for 0.50 mm on T1. This item asks for an elongation.";
          return null;
        },
      },
    ),
  ),
];

export const retrieval = [
  choice(
    "A loop should print one stress for each of 6 loads. The output has 5 numbers. What failed?",
    "Count the loads and count the printed lines.",
    "The loop body should run once per load. An early stop or a skipped row drops one result.",
    "Five lines from six loads means the loop did not visit every load.",
    "The loop did not visit every load. This page does not run Python, and a short printout is not a material failure.",
    "bound",
    [
      opt("page", "This web page failed to run NumPy.", "This page does not run Python or NumPy."),
      opt("bound", "The loop stopped early or skipped a load.", "The count of results should match the count of loads."),
      opt("yield", "The steel yielded, so one stress was omitted.", "Yielding is a material limit. It does not delete a line from a loop."),
    ],
    {
      id: "retrieve:loop",
      title: "Control flow",
      level: "retrieve",
      tags: ["python", "loop"],
      objective: "Diagnose a loop that does not visit every load.",
    },
  ),
  numeric(
    "A rectangular section is 19 mm by 21 mm. What is its area in mm²?",
    "Area in mm² is the product of the two millimetre sides.",
    "Multiply the two dimensions. Do not divide by 1 000 000 for an answer in mm².",
    "The area is 19 mm times 21 mm, in mm².",
    () => 19 * 21,
    0.1,
    0,
    "mm2",
    0,
    {
      id: "retrieve:area",
      title: "Expressions",
      level: "retrieve",
      tags: ["variables", "area"],
      objective: "Evaluate a section area that is not T1.",
      fault: (got) => (Math.abs(got - 800) < 0.1 ? "800 mm2 is T1. This section is 19 mm by 21 mm." : null),
    },
  ),
  numeric(
    "Using the course tie table, 0, 10, 20, and 30 kN against 0, 0.15, 0.30, and 0.45 mm, what does linear interpolation give at 12 kN, in mm?",
    "12 kN sits between 10 and 20. Do not extrapolate and do not jump to 25 kN.",
    "Interpolate between the 10 kN and 20 kN rows.",
    "The value is linear interpolation on the course tie table at 12 kN.",
    () => linearInterpolate([...TIE_TABLE_FORCE_KN], [...TIE_TABLE_ELONGATION_MM], 12),
    0.001,
    3,
    "mm",
    0,
    {
      id: "retrieve:interpolate",
      title: "Numerical method",
      level: "retrieve",
      tags: ["interpolation"],
      objective: "Interpolate at a force the lesson does not print.",
      fault: (got) => (Math.abs(got - 0.375) < 0.001 ? "0.375 mm is the table at 25 kN. 12 kN lies between 10 and 20." : null),
    },
  ),
  choice(
    "A force cell is blank. Three other steel rows are complete. Which rows enter the mean stress?",
    "A blank is not a measurement of zero.",
    "Keep the complete rows and leave the blank row out.",
    "The mean uses complete rows only.",
    "Leave the blank row out. Filling it with zero invents a load.",
    "leave",
    [
      opt("zero", "All four rows, with the blank stored as 0 kN.", "Zero is a real load. A blank cell is not that load."),
      opt("leave", "Only the three complete rows.", "The mean is then a mean of rows that have a force."),
      opt("one", "Only the first complete row.", "Dropping the other complete rows throws away data the file contains."),
    ],
    {
      id: "retrieve:blank",
      title: "Data",
      level: "retrieve",
      tags: ["data", "missing"],
      objective: "Keep a blank cell out of a mean.",
    },
  ),
  numeric(
    "A complete steel row is 13 mm by 17 mm and carries 6 kN. What is the axial stress in MPa?",
    "Stress is force over area for this row alone.",
    "Convert 6 kN and the section to a stress in MPa. Do not average it with the printed steel rows.",
    "The stress is force over area for 13 mm by 17 mm at 6 kN.",
    () => barReport({ name: "B13", material: "steel", length_m: 1, width_mm: 13, depth_mm: 17, force_kN: 6, young_GPa: 200 }).stress_mpa,
    0.01,
    2,
    "MPa",
    0,
    {
      id: "retrieve:stress",
      title: "Calculation",
      level: "retrieve",
      tags: ["stress", "units"],
      objective: "Compute a stress the lessons do not print.",
      fault: (got) => {
        const report = barReport({ name: "B13", material: "steel", length_m: 1, width_mm: 13, depth_mm: 17, force_kN: 6, young_GPa: 200 });
        if (Math.abs(got - report.stress_pa) < 1) return "That magnitude is in pascals. The question asks for megapascals.";
        if (Math.abs(got - 31.25) < 0.02) return "31.25 MPa is T1. This row is 13 mm by 17 mm at 6 kN.";
        return null;
      },
    },
  ),
];

const hangerH1 = { name: "H1", material: "steel", length_m: 1.6, width_mm: 12, depth_mm: 36, force_kN: 11, young_GPa: 200 };
const hangerH3 = { name: "H3", material: "aluminium", length_m: 1.25, width_mm: 18, depth_mm: 22, force_kN: 6.5, young_GPa: 70 };

export const transfer = numeric(
  "Hanger H3 in project/transfer/hanger_bars.csv is aluminium, 1.25 m long, 18 mm by 22 mm, and it carries 6.5 kN. Young's modulus is 70 GPa. What is the axial stress in MPa? study.py runs on your computer. This page does not run Python, pandas, Matplotlib, or pytest, and it does not score the written lines.",
  "Stress is force divided by area. H3 is one accepted row. A blank cell in the same file is not a zero force.",
  "Convert 6.5 kN to newtons and 18 mm by 22 mm to square metres. Divide, then convert pascals to MPa.",
  "The stress is force over area for hanger H3. It is not a measured bar and not a safety proof.",
  () => barReport(hangerH3).stress_mpa,
  0.01,
  2,
  "MPa",
  0,
  {
    id: "transfer:bar",
    title: "Transfer",
    level: "transfer",
    tags: ["workflow", "transfer", "stress"],
    objective: "Carry the bar workflow onto the hanger table, which is not T1.",
    method: "Validate the row, then force over area, in MPa.",
    assumptions: ["prismatic bar", "axial force", "linear elastic modulus", "rectangle section"],
    near: "Keep the stress unstated. H1 is a different hanger, and a blank force is not zero.",
    rubric: [
      "Load hanger_bars.csv and record the row count, the column names, and which cells are blank.",
      "Validate length, both section dimensions, force, and modulus. Keep a blank cell blank.",
      "Report H6, H7, and H8 by name. Do not replace a missing force, a zero width, or a missing modulus with zero.",
      "Calculate area, axial stress, and elongation for each accepted row, with consistent units.",
      "Point at the automated test that locks H1 with a tolerance. This page does not run pytest.",
      "Save a plot of stress against force, with units on both axes, the axis starting at zero, and 250 MPa labelled as a classroom limit.",
      "State what the stresses do not establish: a measured bar, a code check, or a safe member.",
      "Name study.py and the pytest command a classmate runs from courses/02-python-engineering. This page does not run that command.",
    ],
    fault: (got) => {
      const report = barReport(hangerH3);
      const other = barReport(hangerH1);
      if (Math.abs(got - report.stress_pa) < 1) return "That magnitude is in pascals. Divide by 1 000 000 to report megapascals.";
      if (Math.abs(got - report.area_mm2) < 0.1) return "That is the section area in square millimetres, not the stress.";
      if (Math.abs(got - other.stress_mpa) < 0.05) return "That matches a different hanger. The question asks for H3.";
      if (Math.abs(got - 31.25) < 0.02) return "31.25 MPa is T1. H3 is a different section and a different force.";
      return null;
    },
  },
);
