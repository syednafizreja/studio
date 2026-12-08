/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/15-scientific-research-publication/js/manuscript.js";
import { choice, numeric, option, pair } from "./bank.js";

const values = () => snapshot();
const opt = option;

export const problems = [
  pair("00",
    numeric("What is the classroom span, in m?", "The teaching beam.", "8 m.", "A span is not a journal.", () => values().span_m, 1e-9, 0, "m"),
    choice("A research question on this course must name which object?", "Name the beam.", "The teaching beam.", "A journal decision.", "A novelty slogan.", "object", [opt("object", "The teaching beam.", "The object is stated."), opt("journal", "No journal is involved.", "Publication is not offered."), opt("novel", "Novelty is not a span.", "Name the beam.")])),
  pair("01",
    numeric("What is one vertical reaction, in N?", "w L / 2.", "48000 N.", "A unit is required.", () => values().reaction_N, 0.1, 0, "N"),
    choice("Which sentence is evidence?", "Unit and method.", "48000 N from w L / 2.", "About 48000.", "The beam is safe.", "unit", [opt("unit", "The unit and the method are present.", "That is the claim."), opt("bare", "A bare number is not a unit.", "Keep the newton."), opt("safe", "Safety was not calculated.", "No allowable load is stated.")])),
  pair("02",
    numeric("What is the midspan moment, in N m?", "w L^2 / 8.", "96000 N m.", "Do not drop the metre.", () => values().moment_Nm, 0.1, 0, "N m"),
    choice("The moment formula is which statement?", "Equilibrium only.", "Equilibrium of this beam.", "A measurement.", "A code capacity.", "statics", [opt("statics", "No material has entered.", "It is statics."), opt("test", "Nothing was measured.", "Keep it as a model."), opt("code", "No code check is present.", "Do not add one.")])),
  pair("03",
    numeric("What is the bending stress, in MPa?", "M c / I.", "72 MPa.", "Not an allowable stress.", () => values().stress_MPa, 0.01, 2, "MPa"),
    choice("72 MPa establishes which claim?", "The teaching section only.", "Elastic stress of this section.", "An allowable stress.", "Yield.", "model", [opt("model", "No limit stress was given.", "Stop at the model."), opt("allow", "Allowable was not defined.", "Do not invent it."), opt("yield", "No yield stress is stated.", "Do not claim yield.")])),
  pair("04",
    numeric("What is the downward deflection, in m?", "5 w L^4 / (384 E I).", "8/525 m.", "Shear is omitted.", () => values().deflection_m, 1e-6, 6, "m"),
    choice("When is the curve a figure?", "Units and sign.", "When the unit, sign, and load are stated.", "When a second colour is added.", "When a mesh is drawn.", "caption", [opt("caption", "The caption carries the claim.", "Colour is not a unit."), opt("colour", "Colour does not state metres.", "Add the unit."), opt("mesh", "This course does not mesh the beam.", "Stay with the closed form.")])),
  pair("05",
    numeric("What is E, in GPa?", "The teaching modulus.", "210 GPa.", "Not a DOI.", () => values().modulus_GPa, 1e-9, 0, "GPa"),
    choice("Which citation is honest?", "The file you can open.", "python/manuscript.py and the inputs.", "An unopened DOI.", "A review decision.", "file", [opt("file", "That is the calculation.", "Do not invent a DOI."), opt("doi", "No DOI was opened.", "Do not invent one."), opt("review", "No review is recorded.", "Do not invent a decision.")])),
  pair("06",
    numeric("What is the teaching depth, in m?", "Used only as c = depth / 2.", "0.3 m.", "Self-weight is still omitted.", () => values().depth_m, 1e-9, 1, "m"),
    choice("Where does self-weight belong?", "Beside the numbers.", "In the omitted list beside the result.", "Only in a later course.", "As a measured zero.", "omit", [opt("omit", "The reader must see the omission.", "Keep it with the result."), opt("later", "Then this paragraph overclaims.", "State it here."), opt("zero", "It was not measured.", "Do not call it zero load from a test.")])),
  pair("07",
    numeric("Doubled classroom load: one reaction, in N?", "The reaction scales with w.", "96000 N.", "Not the moment.", () => values().doubled_reaction_N, 0.1, 0, "N"),
    choice("Finishing the course establishes what?", "A defence, not a submission.", "You can defend this beam. Publication is not offered.", "A journal submission.", "A degree.", "none", [opt("none", "The course stops at the defence.", "No paper is submitted."), opt("paper", "No submission is made.", "Do not claim one."), opt("degree", "The mark is not a certificate.", "It stays in this browser.")])),
];
