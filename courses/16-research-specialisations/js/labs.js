/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { FLOOR_FRACTION, WHOLE_BUILDING_FRACTION, oneDecimalPercent } from "./specialisation.js";
import { mountLaboratory } from "../../../src/learn/laboratory.js";

const lab = document.body.dataset.lab;
const plot = document.getElementById("plot");
const readout = document.getElementById("readout");

function render() {
  plot.innerHTML = "";
  if (lab === "count") {
    const which = document.querySelector("#which").value;
    const fraction = which === "floor" ? FLOOR_FRACTION : WHOLE_BUILDING_FRACTION;
    const name = which === "floor" ? "Floor median" : "Whole-building median";
    readout.textContent = name + " stored fraction " + fraction + " is " + oneDecimalPercent(fraction).toFixed(1) + " percent to one decimal. A1-A3 screening. Not a life-cycle total. Not recomputed here. 32 of 33 buildings are lighter on the whole-building mark.";
  } else if (lab === "boundary") {
    const claim = document.querySelector("#claim").value;
    const text = {
      shellform: "Course 10 is an educational shell. It is not ShellForm.",
      fuse: "The diagrid frame does not call the Course 11 return map.",
      global: "A non-dominated set from one run is not the global Pareto front.",
      lca: "5.7 percent is one decimal of a stored A1-A3 median, not a life-cycle total.",
      road: "The pavement file is a model. No field measurement was opened.",
    };
    readout.textContent = text[claim];
  } else if (lab === "closed") {
    readout.textContent = "Shake-table tests opened: 0. Field measurements opened: 0. Those zeros are the closed doors, not a claim that the studies found zero effect.";
  } else if (lab === "next") {
    const word = document.querySelector("#word").value;
    const text = {
      oscillator: "Read Course 09. The diaphragm and diagrid repositories are separate.",
      shell: "Read Course 10. ShellForm and the ribs study stay on the hub.",
      map: "Read Course 11. The return map is not the fuse.",
      search: "Read Course 12. The page does not run pymoo.",
      inventory: "Read Course 13. It is not the ShellBench count.",
      pavement: "Read the pavement hub page. There is no pavement course.",
    };
    readout.textContent = text[word];
  }
}

document.querySelectorAll("input, select").forEach((field) => {
  field.addEventListener("input", render);
  field.addEventListener("change", render);
});
render();
if (typeof document !== "undefined") mountLaboratory(document);
