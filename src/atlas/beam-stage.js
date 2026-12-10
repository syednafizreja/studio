/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

import {
  BEAM_LOAD_DEFAULT,
  BEAM_LOAD_MAX,
  BEAM_LOAD_MIN,
  BEAM_LOAD_STEP,
  beamNote,
  beamSvg,
  readoutList,
} from "./beam-model.js";

function paint(load) {
  const figure = document.getElementById("beam-figure");
  const readout = document.getElementById("beam-readout");
  const value = document.getElementById("beam-load-value");
  const note = document.getElementById("beam-note");
  if (figure) figure.innerHTML = beamSvg(load);
  if (readout) readout.innerHTML = readoutList(load);
  if (value) {
    const kn = load / 1000;
    value.textContent = `${kn.toLocaleString("en-GB", { maximumFractionDigits: 3 })} kN/m`;
  }
  if (note) note.textContent = beamNote(load);
}

function mountPlate(instrument) {
  const steps = instrument.querySelectorAll("[data-plate]");
  if (!steps.length) return;
  const show = (name) => {
    instrument.dataset.plate = name;
    steps.forEach((button) => {
      button.setAttribute("aria-pressed", button.dataset.plate === name ? "true" : "false");
    });
  };
  steps.forEach((button) => {
    button.addEventListener("click", () => show(button.dataset.plate));
  });
}

function boot() {
  const range = document.getElementById("beam-load");
  const instrument = document.getElementById("beam-instrument");
  if (instrument) mountPlate(instrument);
  if (!range) return;
  const apply = () => {
    const load = Number(range.value);
    if (!Number.isFinite(load)) return;
    paint(load);
  };
  range.addEventListener("input", apply);
  const down = document.getElementById("beam-load-down");
  const up = document.getElementById("beam-load-up");
  const reset = document.getElementById("beam-reset");
  if (down) {
    down.addEventListener("click", () => {
      range.value = String(Math.max(BEAM_LOAD_MIN, Number(range.value) - BEAM_LOAD_STEP));
      apply();
    });
  }
  if (up) {
    up.addEventListener("click", () => {
      range.value = String(Math.min(BEAM_LOAD_MAX, Number(range.value) + BEAM_LOAD_STEP));
      apply();
    });
  }
  if (reset) {
    reset.addEventListener("click", () => {
      range.value = String(BEAM_LOAD_DEFAULT);
      apply();
      range.focus();
    });
  }
  apply();
}

if (typeof document !== "undefined") boot();
