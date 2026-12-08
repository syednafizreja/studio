/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Catalogue groupings taken from the course pages and the registry.
   Beginner, undergraduate, and graduate on the homepage describe viva
   questions. They are not course levels. */

export const COURSE_META = Object.freeze({
  "01": { subject: "Foundations", level: "opening", tools: ["JavaScript", "Python"] },
  "02": { subject: "Programming", level: "continues", tools: ["Python"] },
  "03": { subject: "Calculus", level: "continues", tools: ["JavaScript"] },
  "04": { subject: "Linear algebra", level: "continues", tools: ["JavaScript"] },
  "05": { subject: "Statics", level: "continues", tools: ["JavaScript"] },
  "06": { subject: "Geometry", level: "continues", tools: ["JavaScript", "Three.js"] },
  "07": { subject: "Finite elements", level: "continues", tools: ["JavaScript"] },
  "08": { subject: "Simulation", level: "continues", tools: ["JavaScript", "CalculiX", "OpenSeesPy"] },
  "09": { subject: "Dynamics", level: "continues", tools: ["JavaScript", "OpenSeesPy"] },
  "10": { subject: "Shells", level: "continues", tools: ["JavaScript", "CalculiX"] },
  "11": { subject: "Materials", level: "continues", tools: ["JavaScript", "Python"] },
  "12": { subject: "Optimisation", level: "continues", tools: ["JavaScript"] },
  "13": { subject: "Carbon", level: "continues", tools: ["JavaScript"] },
  "14": { subject: "Reproducibility", level: "continues", tools: ["Python"] },
  "15": { subject: "Publication", level: "continues", tools: ["JavaScript"] },
  "16": { subject: "Specialisation", level: "continues", tools: ["Reading"] },
});

export function levelLabel(level) {
  if (level === "opening") return "Opening course";
  if (level === "continues") return "Continues from earlier courses";
  return "Level not stated";
}
