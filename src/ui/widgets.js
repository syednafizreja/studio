/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Small DOM pieces shared by the homepage, Studio, and course indexes. */

import { CARD_CAPTION, cardModel } from "../learn/record.js";

export function progressRing({ done, total, label }) {
  const safeTotal = total > 0 ? total : 1;
  const ratio = Math.max(0, Math.min(1, done / safeTotal));
  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 36 36");
  svg.setAttribute("class", "ring");
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", `${done} of ${total}. ${label}`);
  const track = document.createElementNS("http://www.w3.org/2000/svg", "circle");
  track.setAttribute("cx", "18");
  track.setAttribute("cy", "18");
  track.setAttribute("r", "15.5");
  track.setAttribute("class", "ring-track");
  const arc = document.createElementNS("http://www.w3.org/2000/svg", "circle");
  arc.setAttribute("cx", "18");
  arc.setAttribute("cy", "18");
  arc.setAttribute("r", "15.5");
  arc.setAttribute("class", "ring-value");
  const length = 2 * Math.PI * 15.5;
  arc.setAttribute("stroke-dasharray", `${(ratio * length).toFixed(2)} ${length.toFixed(2)}`);
  svg.append(track, arc);
  const text = document.createElement("p");
  text.textContent = `${done} of ${total}. ${label}`;
  const wrap = document.createElement("div");
  wrap.className = "progress-ring";
  wrap.append(svg, text);
  return wrap;
}

export function fillReadout(node, model) {
  node.replaceChildren();
  const list = document.createElement("dl");
  list.className = "readout-list";
  const rows = [
    ["Yours", model.yoursText],
    ["Magnitude", model.magnitude.toFixed(2)],
    ["Left over", model.count ? "Checked on Try" : (model.residual ?? 0).toFixed(2)],
    ["Residual", model.residualText],
  ];
  for (const [name, value] of rows) {
    const wrap = document.createElement("div");
    const term = document.createElement("dt");
    term.textContent = name;
    const data = document.createElement("dd");
    data.textContent = value;
    wrap.append(term, data);
    list.append(wrap);
  }
  node.append(list);
}

export function fillFeedback(node, model) {
  node.hidden = false;
  node.className = model.ok ? "feedback" : "feedback sand";
  node.replaceChildren();
  const status = document.createElement("p");
  status.className = "status-word";
  status.textContent = model.ok ? "Cleared" : "Left over";
  const text = document.createElement("p");
  text.textContent = model.text;
  node.append(status, text);
  if (model.ok && model.why) {
    const why = document.createElement("p");
    why.textContent = model.why;
    node.append(why);
  }
  if (model.ok && model.lessonHref) {
    const link = document.createElement("a");
    link.href = model.lessonHref;
    link.textContent = model.lessonTitle || "Open the lesson";
    node.append(link);
  }
}

export function fillVerification(node, model) {
  node.replaceChildren();
  const rows = [
    ["Condition", model.condition],
    ["Residual", model.residualText],
    ["Residual length", model.residual == null ? "Checked on Try" : String(model.residual.toFixed(2))],
    ["Tolerance", model.tolerance],
  ];
  for (const [name, value] of rows) {
    const wrap = document.createElement("div");
    const term = document.createElement("dt");
    term.textContent = name;
    const data = document.createElement("dd");
    data.textContent = value || "";
    wrap.append(term, data);
    node.append(wrap);
  }
}

export function drawCard(canvas, model) {
  const card = cardModel(model);
  const ctx = canvas.getContext("2d");
  canvas.width = 960;
  canvas.height = 540;
  ctx.fillStyle = "#10161c";
  ctx.fillRect(0, 0, 960, 540);
  ctx.strokeStyle = "#67e8f9";
  ctx.strokeRect(24, 24, 912, 492);
  ctx.fillStyle = "#e7eef3";
  ctx.font = "28px Palatino Linotype, Palatino, Georgia, serif";
  ctx.fillText(card.title, 56, 120);
  ctx.font = "20px Geist, sans-serif";
  ctx.fillText(card.name, 56, 190);
  ctx.fillText(card.date, 56, 230);
  ctx.fillText(card.hash, 56, 270);
  ctx.fillText(card.hashNote, 56, 320);
  ctx.fillText(card.caption, 56, 420);
  return card;
}

export function downloadCard(model) {
  const canvas = document.createElement("canvas");
  const card = drawCard(canvas, model);
  const link = document.createElement("a");
  link.href = canvas.toDataURL("image/png");
  link.download = "academy-record-card.png";
  link.click();
  return card;
}

export function pathList(items, root) {
  const nav = document.createElement("nav");
  nav.className = "start-here";
  nav.setAttribute("aria-label", "Start here");
  const kicker = document.createElement("p");
  kicker.className = "kicker";
  kicker.textContent = "Start here";
  const list = document.createElement("ol");
  for (const item of items) {
    const li = document.createElement("li");
    const link = document.createElement("a");
    link.href = new URL(item.href, root).href;
    link.textContent = item.title;
    const note = document.createElement("span");
    note.textContent = item.note;
    li.append(link, note);
    list.append(li);
  }
  const limit = document.createElement("p");
  limit.textContent = "Later chapters do not finish a pathway. Studio does not replace the lessons. A mark is not a certificate.";
  nav.append(kicker, list, limit);
  return nav;
}

export function helpDrawer() {
  const wrap = document.createElement("div");
  wrap.className = "help-drawer";
  const button = document.createElement("button");
  button.type = "button";
  button.className = "help-open";
  button.textContent = "?";
  button.setAttribute("aria-label", "Help");
  button.setAttribute("aria-expanded", "false");
  button.setAttribute("aria-controls", "help-panel");
  const panel = document.createElement("div");
  panel.id = "help-panel";
  panel.hidden = true;
  panel.setAttribute("role", "dialog");
  panel.setAttribute("aria-labelledby", "help-title");
  const title = document.createElement("h2");
  title.id = "help-title";
  title.textContent = "Help";
  const close = document.createElement("button");
  close.type = "button";
  close.textContent = "Close";
  close.addEventListener("click", () => {
    panel.hidden = true;
    button.setAttribute("aria-expanded", "false");
    button.focus();
  });
  button.addEventListener("click", () => {
    panel.hidden = !panel.hidden;
    button.setAttribute("aria-expanded", panel.hidden ? "false" : "true");
    if (!panel.hidden) close.focus();
  });
  const copy = document.createElement("div");
  copy.append(
    paragraph("Arrow keys move the force you set. Shift with up or down moves it in depth. Drag empty space to look around. The on-screen buttons repeat the same moves."),
    paragraph("Try runs the same check as the tests. Verification details shows the condition, the residual, and the tolerance. Cyan marks your force. Sand marks a miss. The words Yours, Fixed, and Left over name them as well."),
    paragraph("Progress stays in this browser. You can download the record and open it on another device. Nothing is uploaded."),
    paragraph(CARD_CAPTION),
  );
  panel.append(title, copy, close);
  wrap.append(button, panel);
  return wrap;
}

function paragraph(text) {
  const node = document.createElement("p");
  node.textContent = text;
  return node;
}

export { CARD_CAPTION };
