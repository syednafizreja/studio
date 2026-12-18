/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  G_M_S2,
  MINI_PROJECT,
  WORKED_JOINT,
  components2d,
  convertUnit,
  magnitude,
  miniProject,
  jointFromWords,
  twoCableJoint,
  vec,
  weightN,
  workedJoint,
} from "../../courses/01-engineering-foundations/js/foundations.js";
import { choice, numeric, option, pair } from "./bank.js";

const opt = option;

export const problems = [
  pair(
    "00",
    choice(
      "A program prints a cable tension. What does that printout establish on its own?",
      "The computer carries out the equations and the inputs it was given.",
      "Separate the physical object, the mathematical model, and the printed number.",
      "The printout is the result of the equations and the inputs in the program. Strength was not checked.",
      "The printout is the result of the equations and the inputs in the program. A careful sentence still says that strength was not checked.",
      "model",
      [
        opt("safe", "The cable is strong enough.", "A printed tension is not a strength check. The program was not given the force the cable can carry."),
        opt("world", "A particular built joint was measured at that tension.", "The printout does not say that a built joint was measured."),
        opt("model", "The program's equations, with the inputs it was given, produced that tension.", "This is the statement the printout can support."),
      ],
    ),
    choice(
      "The equilibrium residual of a joint model is about zero. What has been established?",
      "A residual checks the equations that were written.",
      "Verification asks whether those equations were solved. Validation asks whether the model is the right one.",
      "A residual near zero means the written equilibrium equations were solved. It does not check strength, and it does not measure the built joint.",
      "A residual near zero means the written equilibrium equations were solved. Strength was not checked.",
      "solved",
      [
        opt("safe", "The joint is safe.", "Safety needs a comparison with what the cables can carry. The residual does not make that comparison."),
        opt("site", "The model matches the structure on site.", "Agreement with the equations is not a measurement of the built structure."),
        opt("solved", "The equations that were written were solved.", "That is the claim a small residual supports."),
      ],
    ),
  ),
  pair(
    "01",
    numeric(
      "Convert 12.5 kN to newtons.",
      "The prefix kilo means one thousand. The force is the same force.",
      "Multiply by 1000 N/kN.",
      "12.5 kN is 12.5 times 1000 N.",
      () => convertUnit(12.5, "kN", "N"),
      1e-6,
      1,
      "N",
    ),
    numeric(
      "Convert 3750 mm to metres.",
      "A metre contains one thousand millimetres. The metre number is smaller than the millimetre count.",
      "Divide the millimetre count by 1000.",
      "3750 mm is 3750 times 0.001 m.",
      () => convertUnit(3750, "mm", "m"),
      1e-9,
      4,
      "m",
      0,
      { fault: (got) => (Math.abs(got - 3750) < 1e-6 ? "That count is still in millimetres. Divide by 1000 before calling it metres." : null) },
    ),
  ),
  pair(
    "02",
    numeric(
      "A force has components 6 kN, 8 kN, and 0 kN. What is its magnitude in kN?",
      "Magnitude is the length of the arrow.",
      "Take the square root of the sum of the squares of the components.",
      "The magnitude is the Euclidean length of (6, 8, 0) kN.",
      () => magnitude(vec(6, 8, 0)),
      1e-9,
      1,
      "kN",
    ),
    numeric(
      "A force has components 4 kN, 4 kN, and 7 kN. What is its magnitude in kN?",
      "Add the squares of all three components before the square root. Do not add the components themselves.",
      "sqrt(4² + 4² + 7²).",
      "The magnitude is the Euclidean length of (4, 4, 7) kN.",
      () => magnitude(vec(4, 4, 7)),
      1e-9,
      3,
      "kN",
    ),
  ),
  pair(
    "03",
    numeric(
      "A 10 kN force is at 150 degrees from the positive x-axis, anticlockwise. What is Fx in kN?",
      "Fx = F cos θ. An angle in the second quadrant has a negative cosine.",
      "Fx = 10 cos 150°.",
      "Fx uses the cosine of 150 degrees on a 10 kN force.",
      () => components2d(10, 150).x,
      0.01,
      3,
      "kN",
    ),
    numeric(
      "A 12 kN force is at 25 degrees from the positive x-axis, anticlockwise. What is Fy in kN?",
      "Fy uses the sine of the angle from the positive x-axis. Cosine is the horizontal component.",
      "Fy = 12 sin 25°. Use degree mode.",
      "Fy is the vertical component of a 12 kN force at 25 degrees.",
      () => components2d(12, 25).y,
      0.01,
      3,
      "kN",
      0,
      {
        near: "Write 12 times the sine of 25 degrees. Do not swap in the cosine, and do not enter the product.",
        fault: (got) => {
          if (Math.abs(got - components2d(12, 25).x) <= 0.02) return "That matches the horizontal component. Fy uses sine.";
          if (Math.abs(got - 12 * Math.sin(25)) <= 0.05) return "The angle was treated as radians. This course states angles in degrees.";
          return null;
        },
      },
    ),
  ),
  pair(
    "04",
    numeric(
      "Two cables carry a 5 kN downward load. Cable A is at 135 degrees and cable B is at 45 degrees. What is the tension in cable A, in kN?",
      "Write the sum of horizontal components as zero and the sum of vertical components as zero.",
      "The load is downward. Solve the two equilibrium equations for the two tensions.",
      "Cable A comes from the two equilibrium equations at 5 kN, 135 degrees, and 45 degrees.",
      () => twoCableJoint({ loadKN: 5, thetaADeg: 135, thetaBDeg: 45 }).tensionA,
      0.01,
      3,
      "kN",
    ),
    numeric(
      "A 7 kN load points downward. Cable A is at 160 degrees from the positive x-axis and cable B is at 40 degrees. What is the tension in cable A, in kN?",
      "Write the sum of the horizontal components as zero and the sum of the vertical components as zero.",
      "TA cos 160° + TB cos 40° = 0, and TA sin 160° + TB sin 40° = 7. Solve for TA.",
      "Cable A comes from equilibrium at 7 kN, 160 degrees, and 40 degrees.",
      () => twoCableJoint({ loadKN: 7, thetaADeg: 160, thetaBDeg: 40 }).tensionA,
      0.02,
      3,
      "kN",
      0,
      {
        near: "Keep TA as the unknown while you eliminate TB. The 7 kN load is not itself a cable tension.",
        fault: (got) => {
          const joint = twoCableJoint({ loadKN: 7, thetaADeg: 160, thetaBDeg: 40 });
          if (Math.abs(got - joint.tensionB) <= 0.02) return "That matches cable B. The question asks for cable A.";
          if (Math.abs(got - 7) <= 0.02) return "7 kN is the downward load. The cable tension comes from the two equilibrium equations.";
          return null;
        },
      },
    ),
  ),
  pair(
    "05",
    numeric(
      `A mass of 50 kg hangs in standard gravity, g = ${G_M_S2} m/s². What is its weight in newtons?`,
      "Weight is a force. It is mass times g.",
      "W = 50 × g, and the unit is the newton.",
      "Weight is mass times the course value of g.",
      () => weightN(50),
      0.05,
      2,
      "N",
    ),
    numeric(
      `A mass of 20 kg hangs in the same gravity, g = ${G_M_S2} m/s². What is its weight in newtons?`,
      "Use the same g. The mass is the only change.",
      "W = 20 × g.",
      "Weight is 20 kg times the course value of g.",
      () => weightN(20),
      0.05,
      2,
      "N",
    ),
  ),
  pair(
    "06",
    numeric(
      `The worked joint is ${WORKED_JOINT.loadKN} kN downward, ${WORKED_JOINT.aboveNegativeXDeg} degrees above the negative x-axis, and ${WORKED_JOINT.abovePositiveXDeg} degrees above the positive x-axis. What is the tension in cable A, in kN?`,
      "Resolve both cables, then set the sum of each component to zero.",
      "Two tensions are the two unknowns in ΣFx = 0 and ΣFy = 0.",
      "Cable A is the worked joint solved by the course equilibrium function.",
      () => workedJoint().tensionA,
      0.02,
      3,
      "kN",
    ),
    numeric(
      "A 6 kN load points downward. Cable A rises 25 degrees above the negative x-axis. Cable B rises 50 degrees above the positive x-axis. What is the tension in cable B, in kN?",
      "Translate each rise into an angle from the positive x-axis before using cosine and sine.",
      "Cable A is at 155 degrees. Cable B is at 50 degrees. Solve both equilibrium equations for cable B.",
      "Cable B is the second unknown for 6 kN, with those two rises.",
      () => jointFromWords({ loadKN: 6, aboveNegativeXDeg: 25, abovePositiveXDeg: 50 }).tensionB,
      0.02,
      3,
      "kN",
      0,
      {
        near: "This is not the worked joint. Leave cable B unknown until you ask for the worked solution.",
        fault: (got) => {
          const joint = jointFromWords({ loadKN: 6, aboveNegativeXDeg: 25, abovePositiveXDeg: 50 });
          if (Math.abs(got - joint.tensionA) <= 0.02) return "That matches cable A. The question asks for cable B.";
          if (Math.abs(got - workedJoint().tensionB) <= 0.02) return "That is cable B of the worked joint. This item uses a different load and different angles.";
          return null;
        },
      },
    ),
  ),
  pair(
    "07",
    numeric(
      "The worked joint is solved again with the load doubled to 20 kN. The angles stay at 150 degrees and 45 degrees. What is the tension in cable A, in kN?",
      "For this model the equations are linear in the load.",
      "With the angles fixed, both tensions double when the load doubles.",
      "Cable A at 20 kN is the worked geometry with the load doubled.",
      () => twoCableJoint({ loadKN: 20, thetaADeg: 150, thetaBDeg: 45 }).tensionA,
      0.02,
      3,
      "kN",
    ),
    numeric(
      "A 15 kN load points downward. Cable A rises 40 degrees above the negative x-axis. Cable B rises 50 degrees above the positive x-axis. What is the tension in cable A, in kN?",
      "These angles are not the worked pair, so the tensions do not simply double.",
      "Cable A is at 140 degrees and cable B is at 50 degrees. Solve the two equilibrium equations for cable A.",
      "Cable A comes from equilibrium at 15 kN with those two rises.",
      () => jointFromWords({ loadKN: 15, aboveNegativeXDeg: 40, abovePositiveXDeg: 50 }).tensionA,
      0.02,
      3,
      "kN",
      0,
      {
        near: "Doubling applies only when the angles stay fixed. Write the two equations again and keep cable A unknown.",
        fault: (got) => {
          const joint = jointFromWords({ loadKN: 15, aboveNegativeXDeg: 40, abovePositiveXDeg: 50 });
          if (Math.abs(got - joint.tensionB) <= 0.02) return "That matches cable B. The question asks for cable A.";
          const doubled = twoCableJoint({ loadKN: 20, thetaADeg: 150, thetaBDeg: 45 });
          if (Math.abs(got - doubled.tensionA) <= 0.02 || Math.abs(got - doubled.tensionB) <= 0.02) {
            return "That belongs to the doubled worked joint, whose angles are 150 and 45 degrees. These angles are different.";
          }
          return null;
        },
      },
    ),
  ),
  pair(
    "08",
    numeric(
      `The mini-project joint is ${MINI_PROJECT.loadKN} kN downward, ${MINI_PROJECT.aboveNegativeXDeg} degrees above the negative x-axis, and ${MINI_PROJECT.abovePositiveXDeg} degrees above the positive x-axis. What is the tension in cable A, in kN?`,
      "This is a new pair of angles. The worked numbers do not carry over.",
      "Write ΣFx = 0 and ΣFy = 0 again, then solve for cable A.",
      "Cable A is the mini-project joint solved by the course equilibrium function.",
      () => miniProject().tensionA,
      0.01,
      3,
      "kN",
    ),
    numeric(
      "A new joint carries 11 kN downward. Cable A rises 35 degrees above the negative x-axis. Cable B rises 55 degrees above the positive x-axis. What is the tension in cable B, in kN?",
      "This is not the mini-project joint. The load and both angles are different.",
      "Translate the rises to angles from the positive x-axis, write both equilibrium equations, and solve for cable B.",
      "Cable B is the second unknown for 11 kN with those two rises.",
      () => jointFromWords({ loadKN: 11, aboveNegativeXDeg: 35, abovePositiveXDeg: 55 }).tensionB,
      0.02,
      3,
      "kN",
      0,
      {
        near: "Do not reuse the mini-project tensions. Keep cable B unknown in the two equations.",
        fault: (got) => {
          const joint = jointFromWords({ loadKN: 11, aboveNegativeXDeg: 35, abovePositiveXDeg: 55 });
          if (Math.abs(got - joint.tensionA) <= 0.02) return "That matches cable A. The question asks for cable B.";
          const mini = miniProject();
          if (Math.abs(got - mini.tensionA) <= 0.02 || Math.abs(got - mini.tensionB) <= 0.02) {
            return "That is a mini-project tension. This item uses a different load and different angles.";
          }
          return null;
        },
      },
    ),
  ),
];

const transferJoint = { loadKN: 12, aboveNegativeXDeg: 25, abovePositiveXDeg: 55 };

export const retrieval = [
  numeric(
    "Convert 850 mm to metres.",
    "A metre contains one thousand millimetres.",
    "Divide the millimetre count by 1000.",
    "850 mm is 850 times 0.001 m.",
    () => convertUnit(850, "mm", "m"),
    1e-9,
    4,
    "m",
    0,
    {
      id: "retrieve:length",
      title: "Units",
      level: "retrieve",
      tags: ["units", "length"],
      objective: "Convert a length that is not the worked example.",
      fault: (got) => (Math.abs(got - 850) < 1e-6 ? "That count is still in millimetres. Divide by 1000 before calling it metres." : null),
    },
  ),
  numeric(
    "A force has components 9 kN, 12 kN, and 0 kN. What is its magnitude in kN?",
    "Magnitude is the length of the arrow, not the sum of the components.",
    "Take the square root of 9² + 12² + 0².",
    "The magnitude is the Euclidean length of (9, 12, 0) kN.",
    () => magnitude(vec(9, 12, 0)),
    1e-9,
    3,
    "kN",
    0,
    {
      id: "retrieve:magnitude",
      title: "Vectors",
      level: "retrieve",
      tags: ["vectors", "magnitude"],
      objective: "Retrieve magnitude for a triple that is not the 5-12-13 example.",
      fault: (got) => {
        if (Math.abs(got - 21) < 1e-6) return "That is the sum of the components. Magnitude uses the square root of the sum of squares.";
        if (Math.abs(got - 13) < 1e-6) return "13 belongs to the 5-12-13 triple. These components are 9, 12, and 0.";
        return null;
      },
    },
  ),
  numeric(
    "One force of 8 kN is at 200 degrees from the positive x-axis, anticlockwise. This is one force, not a two-cable joint. What is Fx in kN?",
    "Fx uses cosine. An angle in the third quadrant has a negative cosine.",
    "Fx = 8 cos 200°. Keep the sign cosine returns.",
    "Fx is the horizontal component of an 8 kN force at 200 degrees.",
    () => components2d(8, 200).x,
    0.01,
    3,
    "kN",
    0,
    {
      id: "retrieve:component",
      title: "Components",
      level: "retrieve",
      tags: ["trigonometry", "sign"],
      objective: "Resolve a force whose horizontal component is negative.",
      near: "Leave the product unstated. A positive result would point into the first quadrant, not along 200 degrees.",
      fault: (got) => (Math.abs(got - components2d(8, 200).y) <= 0.02 ? "That matches the sine component. Fx uses cosine." : null),
    },
  ),
  numeric(
    "A 4 kN load points downward. Cable A rises 20 degrees above the negative x-axis. Cable B rises 70 degrees above the positive x-axis. What is the tension in cable A, in kN? A residual near zero checks the solve. It does not check strength.",
    "Translate the rises, then write both equilibrium equations.",
    "Cable A is at 160 degrees and cable B is at 70 degrees. Solve for cable A.",
    "Cable A is the first unknown for 4 kN with those two rises.",
    () => jointFromWords({ loadKN: 4, aboveNegativeXDeg: 20, abovePositiveXDeg: 70 }).tensionA,
    0.02,
    3,
    "kN",
    0,
    {
      id: "retrieve:equilibrium",
      title: "Equilibrium",
      level: "retrieve",
      tags: ["equilibrium", "residual"],
      objective: "Solve a joint that is neither the worked example nor the mini-project.",
      near: "Keep cable A unknown. The residual is a check you do after both tensions exist, and it is not the answer.",
      fault: (got) => {
        const joint = jointFromWords({ loadKN: 4, aboveNegativeXDeg: 20, abovePositiveXDeg: 70 });
        if (Math.abs(got - joint.tensionB) <= 0.02) return "That matches cable B. The question asks for cable A.";
        if (Math.abs(got - 4) <= 0.02) return "4 kN is the downward load. The cable tension comes from the two equilibrium equations.";
        return null;
      },
    },
  ),
];

export const transfer = numeric(
  "A joint carries 12 kN straight down. Cable A rises 25 degrees above the negative horizontal. Cable B rises 55 degrees above the positive horizontal. Both cables carry tension only. The joint is a particle. Angles in cosine and sine are measured from the positive x-axis, anticlockwise. What is the tension in cable B, in kN? Write the seven lines in the box. This page does not score that writing.",
  "Translate both rises, then write equilibrium on each axis before any arithmetic.",
  "Cable A is at 155 degrees and cable B is at 55 degrees. Solve the two equations for cable B, then substitute both tensions back.",
  "Cable B is the second unknown for 12 kN with those two rises. A residual near zero verifies the solve and does not show that the joint is safe.",
  () => jointFromWords(transferJoint).tensionB,
  0.02,
  3,
  "kN",
  0,
  {
    id: "transfer:joint",
    title: "Transfer",
    level: "transfer",
    tags: ["equilibrium", "transfer"],
    objective: "Carry the joint relation into a loading arrangement that is not a worked example.",
    method: "Verbal angles to absolute angles, then two equilibrium equations.",
    assumptions: ["tension only", "particle joint", "vertical load", "angles from positive x"],
    near: "Name both unknown tensions in the two equations. Do not enter the 12 kN load as a cable tension.",
    rubric: [
      "Describe the physical system: which members meet, and which way the 12 kN load acts.",
      "Sketch a free-body diagram. Put +x to the right and +y up, and mark both cable angles from the positive x-axis.",
      "Name the two unknown tensions and the known load, each with a unit.",
      "Write the horizontal equilibrium equation and the vertical equilibrium equation before any arithmetic.",
      "Solve for the tension in cable B and keep the unit.",
      "Substitute both tensions back and state the equilibrium residual.",
      "State the assumptions you used. Say that the residual does not establish strength, a site measurement, or a safe structure.",
    ],
    fault: (got) => {
      const joint = jointFromWords(transferJoint);
      if (Math.abs(got - joint.tensionA) <= 0.02) return "That matches cable A. The question asks for cable B.";
      if (Math.abs(got - 12) <= 0.02) return "12 kN is the downward load. A cable tension comes from the two equilibrium equations.";
      return null;
    },
  },
);
