/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import { deflectionM, momentNm, reactionN, stressPa } from "./manuscript.js";
import { mountLaboratory } from "../../../src/learn/laboratory.js";

const lab = document.body.dataset.lab;
const plot = document.getElementById("plot");
const readout = document.getElementById("readout");

function numberValue(id, fallback) {
  const node = document.querySelector(id);
  if (!node) return fallback;
  const value = Number(node.value);
  return Number.isFinite(value) ? value : fallback;
}

function drawBeam(load, span) {
  const reaction = reactionN(load, span);
  const moment = momentNm(load, span);
  const stress = stressPa(load, span) / 1e6;
  const deflection = deflectionM(load, span);
  plot.innerHTML = '<line x1="80" y1="120" x2="560" y2="150" stroke="#ecebe8" stroke-width="4"/><text x="80" y="40" fill="#ecebe8">Teaching beam</text>';
  readout.textContent = [
    "Load " + load + " N/m, span " + span + " m.",
    "Each reaction " + reaction.toFixed(1) + " N.",
    "Midspan sagging moment " + moment.toFixed(1) + " N m.",
    "Bending stress " + stress.toFixed(2) + " MPa. No allowable stress is stated.",
    "Downward deflection " + deflection.toFixed(6) + " m.",
    "Self-weight and shear deformation are omitted. No material limit and no code check are stated. This is not a measured beam and not a publication.",
  ].join(" ");
}

function render() {
  if (lab === "beam") {
    drawBeam(numberValue("#load", 12000), numberValue("#span", 8));
  } else if (lab === "figure") {
    const on = document.querySelector("#units").checked;
    drawBeam(12000, 8);
    readout.textContent = on
      ? "The unit line is on. Downward deflection is 8/525 m for the classroom case. The curve is a teaching figure."
      : "The unit line is off. The curve is not yet a figure.";
  } else if (lab === "citation") {
    const object = document.querySelector("#object").value;
    const text = {
      file: "python/manuscript.py is the calculation, with the stated inputs.",
      doi: "An unopened DOI is not a citation you may invent.",
      review: "No review decision is recorded in this course.",
    };
    plot.innerHTML = "";
    readout.textContent = text[object];
  } else if (lab === "defence") {
    const doubled = document.querySelector("#double").checked;
    drawBeam(doubled ? 24000 : 12000, 8);
    readout.textContent += doubled
      ? " The load is doubled. 96000 N is a reaction, not the classroom moment."
      : " Classroom load. Publication is not offered.";
  }
}

document.querySelectorAll("input, select").forEach((field) => {
  field.addEventListener("input", render);
  field.addEventListener("change", render);
});
render();
if (typeof document !== "undefined") mountLaboratory(document);
