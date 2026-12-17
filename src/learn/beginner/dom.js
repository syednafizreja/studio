/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Small DOM helpers for the beginner panels.
   The panels are JavaScript. They do not run Python. */

export function ensureStyle(moduleUrl) {
  const href = new URL("../../../src/learn/beginner/widgets.css", moduleUrl).href;
  if (document.querySelector(`link[data-beginner-style="1"][href="${href}"]`)) return;
  const link = document.createElement("link");
  link.rel = "stylesheet";
  link.href = href;
  link.dataset.beginnerStyle = "1";
  document.head.appendChild(link);
}

export function el(tag, props = {}) {
  const node = document.createElement(tag);
  for (const [key, value] of Object.entries(props)) {
    if (value == null || value === false) continue;
    if (key === "class") node.className = value;
    else if (key === "text") node.textContent = value;
    else node.setAttribute(key, value === true ? "" : String(value));
  }
  return node;
}

export function svg(tag, props = {}) {
  const node = document.createElementNS("http://www.w3.org/2000/svg", tag);
  for (const [key, value] of Object.entries(props)) node.setAttribute(key, String(value));
  return node;
}

export function say(node, state, text) {
  node.dataset.state = state;
  node.textContent = text;
}

export function slider(name, label, min, max, step, value, onInput) {
  const input = el("input", {
    type: "range",
    min,
    max,
    step,
    value,
    "aria-label": label,
  });
  const read = el("span", { class: "readout", text: String(value) });
  input.addEventListener("input", () => {
    read.textContent = input.value;
    onInput(Number(input.value), input);
  });
  const wrap = el("label", { class: "slider" });
  wrap.append(label, input, read);
  wrap.dataset.name = name;
  return { wrap, input, read };
}

export function choice(label, name, options) {
  const wrap = el("label", { class: "choice" });
  const select = el("select", { "aria-label": label });
  for (const option of options) {
    select.append(el("option", { value: option.value, text: option.label }));
  }
  wrap.append(label, select);
  wrap.dataset.name = name;
  return { wrap, select };
}

export function button(label, onClick) {
  const node = el("button", { type: "button", text: label });
  node.addEventListener("click", onClick);
  return node;
}

export function statusLine() {
  return el("p", { class: "beginner-status", role: "status", "aria-live": "polite" });
}

export function figure() {
  const node = svg("svg", { viewBox: "0 0 320 240", role: "img" });
  node.classList.add("figure");
  return node;
}

export function axes(board, ox, oy) {
  board.append(svg("line", { x1: 24, y1: oy, x2: 300, y2: oy, class: "axis" }));
  board.append(svg("line", { x1: ox, y1: 16, x2: ox, y2: 220, class: "axis" }));
  const right = svg("text", { x: 286, y: oy - 6 });
  right.textContent = "+x";
  const up = svg("text", { x: ox + 6, y: 28 });
  up.textContent = "+y";
  board.append(right, up);
}

export function arrow(board, x1, y1, x2, y2, label) {
  board.append(svg("line", { x1, y1, x2, y2, class: "arrow" }));
  const text = svg("text", { x: x2 + 4, y: y2 });
  text.textContent = label;
  board.append(text);
}

export function paintPlace(doc) {
  const id = doc.body?.dataset?.lesson;
  if (!/^\d\d$/.test(id || "")) return;
  if (doc.querySelector(".lesson-place")) return;
  const heading = doc.querySelector("h1");
  if (!heading) return;
  const total = doc.querySelectorAll("ol.path a").length;
  const node = el("p", {
    class: "lesson-place",
    text: `Lesson ${id}. This course has ${total} lessons. Read the section, use the panel, then try the check already on the page.`,
  });
  heading.insertAdjacentElement("afterend", node);
}

export function keysNote() {
  return el("p", {
    class: "keys",
    text: "Tab reaches each control. Arrow keys move a slider.",
  });
}
