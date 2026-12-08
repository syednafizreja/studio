/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. Small DOM helpers for lesson visuals. */

export function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(attrs)) {
    if (key === "class") node.className = value;
    else if (key.startsWith("on") && typeof value === "function") node.addEventListener(key.slice(2), value);
    else if (value === true) node.setAttribute(key, "");
    else if (value !== false && value != null) node.setAttribute(key, String(value));
  }
  for (const child of children.flat()) {
    if (child == null || child === false) continue;
    node.append(child instanceof Node ? child : document.createTextNode(String(child)));
  }
  return node;
}

export function num(value, digits = 3) {
  if (!Number.isFinite(value)) return "not a finite number";
  const sign = value < 0 ? "-" : "";
  return `${sign}${trim(Math.abs(value), digits)}`;
}

export function mpa(pascals) {
  if (!Number.isFinite(pascals)) return "not a finite number";
  const sign = pascals < 0 ? "-" : "";
  return `${sign}${trim(Math.abs(pascals) / 1e6, 3)} MPa`;
}

export function mm(metres) {
  if (!Number.isFinite(metres)) return "not a finite number";
  const sign = metres < 0 ? "-" : "";
  return `${sign}${trim(Math.abs(metres) * 1000, 3)} mm`;
}

function trim(value, digits) {
  return value.toLocaleString("en-GB", { maximumFractionDigits: digits });
}

export function svg(body, label) {
  return `<svg viewBox="0 0 520 220" role="img" aria-label="${label}">${body}</svg>`;
}

export function mountPanel(host, build) {
  const state = { revealed: false, choice: "", check: "" };
  const set = (patch) => {
    if (patch.reset) {
      for (const key of Object.keys(state)) delete state[key];
      state.revealed = false;
      state.choice = "";
      state.check = "";
      state.invalid = "";
    } else {
      Object.assign(state, patch);
    }
    paint();
  };
  let slots;
  const paint = () => {
    const model = build(state, set);
    if (!slots) slots = draw(host, model, state, set);
    slots.svg.innerHTML = model.svg;
    slots.equation.textContent = model.equation;
    slots.explain.textContent = model.explain;
    slots.assumptions.textContent = model.assumptions;
    slots.misconception.textContent = model.misconception;
    slots.note.textContent = state.revealed
      ? (model.predict.options.find((option) => option.id === state.choice)?.because || "")
      : "The numbers stay hidden until you choose.";
    slots.readout.hidden = !state.revealed;
    slots.readout.replaceChildren(...model.rows.map(([name, value]) => el("div", {}, el("dt", {}, name), el("dd", {}, value))));
    slots.checkNote.textContent = state.check
      ? (model.check.options.find((option) => option.id === state.check)?.because || "")
      : "";
    if (slots.invalid) slots.invalid.textContent = state.invalid || "";
    host.querySelectorAll("input[data-key]").forEach((input) => {
      const key = input.dataset.key;
      input.value = state[key] != null ? String(state[key]) : input.dataset.initial;
    });
    for (const control of slots.controls) {
      const output = control.querySelector("output");
      const input = control.querySelector("input[type='range']");
      if (output && input) output.textContent = num(Number(input.value), 4);
    }
  };
  paint();
}

function draw(host, model, state, set) {
  const svgSlot = el("div", { class: "visual-stage" });
  const controls = el("div", { class: "visual-controls" });
  for (const control of model.controls || []) {
    if (control instanceof Node) {
      controls.append(control);
      continue;
    }
    const input = el("input", {
      type: "range",
      min: String(control.min),
      max: String(control.max),
      step: String(control.step),
      value: String(control.value),
      "data-key": control.key,
      "data-initial": String(control.value),
      oninput: (event) => set({ [control.key]: Number(event.target.value), invalid: "" }),
    });
    controls.append(el("label", {}, `${control.label}${control.unit ? ` (${control.unit})` : ""}`, input, el("output", {}, num(control.value, 4))));
  }
  controls.append(el("button", {
    type: "button",
    class: "visual-reset",
    onclick: () => set({ reset: true }),
  }, "Reset"));
  const invalid = el("p", { class: "visual-feedback" });
  const readout = el("dl", { class: "visual-readout" });
  readout.hidden = true;
  const note = el("p", { class: "visual-feedback" });
  const equation = el("p", { class: "visual-equation" });
  const explain = el("p", {});
  const assumptions = el("p", { class: "visual-note" });
  const misconception = el("p", { class: "visual-note" });
  const checkNote = el("p", { class: "visual-feedback" });
  const predict = el("form", { class: "visual-predict" },
    el("p", { class: "visual-kicker" }, "Predict"),
    el("p", {}, model.predict.question),
    ...model.predict.options.map((option) => el("button", {
      type: "button",
      onclick: () => set({ revealed: true, choice: option.id }),
    }, option.label)),
  );
  const check = el("div", { class: "visual-check" },
    el("p", { class: "visual-kicker" }, "Check"),
    el("p", {}, model.check.prompt),
    ...model.check.options.map((option) => el("button", {
      type: "button",
      onclick: () => set({ check: option.id }),
    }, option.label)),
    checkNote,
    el("p", { class: "visual-note" }, "This check stays in the page. It does not mark the lesson and it is not a grade."),
  );
  host.append(el("div", { class: "visual-grid" },
    el("div", { class: "visual-copy" }, predict, note, equation, explain, assumptions, misconception, check),
    el("div", { class: "visual-side" }, svgSlot, controls, invalid, readout),
  ));
  return { svg: svgSlot, equation, explain, assumptions, misconception, note, readout, checkNote, invalid, controls: [...controls.querySelectorAll("label")] };
}
