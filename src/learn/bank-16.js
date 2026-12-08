/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { snapshot } from "../../courses/16-research-specialisations/js/specialisation.js";
import { choice, numeric, option, pair } from "./bank.js";

const values = () => snapshot();
const opt = option;

export const problems = [
  pair("00",
    numeric("How many studies are on the research hub?", "The public index.", "7.", "This course adds none.", () => values().hub_studies, 1e-9, 0, "1"),
    choice("A specialisation here is which pair?", "Course and record.", "A classroom course and a separate research record.", "A rerun of the repository.", "A finished licence.", "split", [opt("split", "They are not the same calculation.", "Keep the pair."), opt("same", "This page does not rerun a repository.", "Do not merge them."), opt("done", "No licence is offered.", "A licence is not this course.")])),
  pair("01",
    numeric("How many shake-table tests were opened?", "The closed door.", "Zero.", "A teaching pulse is not a table.", () => values().shake_table_tests, 1e-9, 0, "1"),
    choice("Which page teaches the classroom oscillator?", "Course 09.", "Course 09.", "The diaphragm repository as the lesson.", "A shake-table report.", "course", [opt("course", "The repositories are separate.", "Use Course 09 for the oscillator."), opt("diaphragm", "That repository is a study.", "Do not call it the lesson."), opt("table", "None was opened.", "Keep the count at zero.")])),
  pair("02",
    numeric("How many field measurements does the shells lesson add?", "None were opened.", "Zero.", "Course 10 is not a test.", () => values().field_measurements, 1e-9, 0, "1"),
    choice("Course 10 is which object?", "Educational shell.", "An educational shell course.", "The ShellForm campaign.", "A measured capacity.", "ten", [opt("ten", "It is not ShellForm.", "Keep the names apart."), opt("form", "ShellForm stays in its repository.", "Do not merge them."), opt("test", "No measured capacity was opened.", "Do not invent one.")])),
  pair("03",
    numeric("How many coupon tests does this lesson open?", "Synthetic identification is not a coupon.", "Zero.", "The fuse is a different object.", () => values().field_measurements, 1e-9, 0, "1"),
    choice("The diagrid fuse is which object?", "Not the return map.", "Not the Course 11 return map.", "The same function as Course 11.", "A coupon test.", "map", [opt("map", "The frame does not call that update.", "Keep the boundary."), opt("same", "That erases the boundary.", "Say they differ."), opt("coupon", "None was opened.", "Do not claim a test.")])),
  pair("04",
    numeric("How many classroom courses are named before pavement?", "09, 10, 11, 12, and 13.", "5.", "Pavement is not one of them.", () => values().named_courses, 1e-9, 0, "1"),
    choice("A non-dominated set from one run is which object?", "Finite.", "The designs that run found.", "The global Pareto front.", "The Course 12 page rerun as the diagrid.", "finite", [opt("finite", "It is not a global proof.", "Say finite."), opt("global", "A finite run does not prove the global front.", "Do not claim it."), opt("course", "The page does not run pymoo.", "The campaign stays in the repository.")])),
  pair("05",
    numeric("Whole-building median, in percent to one decimal?", "From the stored 0.0566346.", "5.7.", "Not a life-cycle total.", () => values().whole_percent, 0.05, 1, "percent"),
    choice("The 5.7 percent figure is which claim?", "A1-A3.", "An A1-A3 screening median.", "A whole-life total.", "A seismic-safety result.", "a1", [opt("a1", "The boundary is part of the number.", "Keep A1-A3."), opt("lca", "Use and end of life are outside it.", "Do not widen it."), opt("safe", "The count is not a safety claim.", "Refuse that reading.")])),
  pair("06",
    numeric("How many pavement field measurements were opened?", "The model is not the road.", "Zero.", "There is no pavement course.", () => values().field_measurements, 1e-9, 0, "1"),
    choice("Where is the pavement record?", "The hub.", "On the research hub, not as its own course.", "As if Course 13 were that file.", "As a measured road.", "hub", [opt("hub", "There is no pavement course.", "Use the hub."), opt("13", "Course 13 is a classroom inventory.", "Do not swap them."), opt("road", "No measurement was opened.", "Keep the zero.")])),
  pair("07",
    numeric("How many classroom courses does this pathway name, excluding pavement?", "Five.", "5.", "Pavement is a research record.", () => values().named_courses, 1e-9, 0, "1"),
    choice("Finishing Course 16 establishes what?", "Boundaries.", "You can name the boundary of each study. Pathway 12 is available now.", "A professional licence.", "That the repositories were rerun.", "open", [opt("open", "No licence is offered, and the studies are not rerun.", "The pathway is available now."), opt("licence", "No licence is offered.", "Do not claim one."), opt("rerun", "The repositories were not rerun.", "Say so.")])),
];
