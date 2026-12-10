/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Short checks for a learner who already knows the opening ideas.
   A pass records a skip. It does not record mastery. */

import { judge } from "../balance.js";
import { workedJoint, magnitude, add, vec } from "../../courses/01-engineering-foundations/js/foundations.js";

export const STUDIO_SKIP_IDS = ["push", "still", "match"];
export const COURSE01_SKIP_IDS = ["01:00", "01:01", "01:02"];

export const STUDIO_DIAGNOSTIC = [
  {
    id: "still",
    prompt: "Nothing else pushes the point. Which force leaves it still?",
    options: [
      { id: "push", label: "A force of length 1 along x", student: [1, 0, 0] },
      { id: "none", label: "No force", student: [0, 0, 0] },
    ],
    correct: "none",
    goal: { type: "hold" },
    fixed: [],
  },
  {
    id: "match",
    prompt: "A fixed force is [1, 0, 0]. Which student force cancels it?",
    options: [
      { id: "same", label: "Another force [1, 0, 0]", student: [1, 0, 0] },
      { id: "opposite", label: "The opposite force [-1, 0, 0]", student: [-1, 0, 0] },
    ],
    correct: "opposite",
    goal: { type: "hold" },
    fixed: [[1, 0, 0]],
  },
  {
    id: "weight",
    prompt: "A force [0, -1, 0] points down. Which force holds the point?",
    options: [
      { id: "down", label: "Another downward force", student: [0, -1, 0] },
      { id: "up", label: "An equal upward force", student: [0, 1, 0] },
    ],
    correct: "up",
    goal: { type: "hold" },
    fixed: [[0, -1, 0]],
  },
];

export function gradeDiagnostic(items, answers) {
  return items.map((item) => {
    const choice = item.options.find((option) => option.id === answers[item.id]);
    const result = choice
      ? judge(item.goal, item.fixed, choice.student)
      : { ok: false, leftover: null, force: [0, 0, 0] };
    return {
      id: item.id,
      ok: Boolean(choice && choice.id === item.correct && result.ok),
      residual: Number.isFinite(result.leftover) ? result.leftover : null,
    };
  });
}

export function course01Items() {
  const joint = workedJoint();
  const five = magnitude(vec(3, 4, 0));
  const cancelled = magnitude(add(vec(1, 0, 0), vec(-1, 0, 0)));
  return [
    {
      id: "joint",
      prompt: "The worked two-cable joint is checked with twoCableJoint. Its residual magnitude is nearest to which value?",
      options: [
        { id: "near-zero", label: "0" },
        { id: "load", label: "10" },
        { id: "angle", label: "45" },
      ],
      correct: "near-zero",
      residual: joint.residualMagnitude,
      pass: joint.residualMagnitude < 1e-6,
    },
    {
      id: "length",
      prompt: "What is the magnitude of the vector (3, 4)?",
      options: [
        { id: "five", label: "5" },
        { id: "seven", label: "7" },
        { id: "twelve", label: "12" },
      ],
      correct: "five",
      residual: Math.abs(five - 5),
      pass: Math.abs(five - 5) < 1e-9,
    },
    {
      id: "cancel",
      prompt: "What is the magnitude of (1, 0) added to (-1, 0)?",
      options: [
        { id: "zero", label: "0" },
        { id: "one", label: "1" },
        { id: "two", label: "2" },
      ],
      correct: "zero",
      residual: cancelled,
      pass: cancelled < 1e-9,
    },
  ];
}

export function gradeCourse01(answers) {
  return course01Items().map((item) => ({
    id: item.id,
    ok: answers[item.id] === item.correct && item.pass,
    residual: item.residual,
    tolerance: "The Course 01 helper decides the number. A skip is not mastery.",
  }));
}
