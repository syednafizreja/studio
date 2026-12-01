import { clampArrow, judge } from "./balance.js";
import { rooms } from "./rooms.js";
import { createStage } from "./stage.js";

const KEY = "studio-arrows-cleared";
const FLIGHT = 1.6;

const kicker = document.getElementById("kicker");
const title = document.getElementById("title");
const prompt = document.getElementById("prompt");
const feedback = document.getElementById("feedback");
const caveat = document.getElementById("caveat");
const path = document.getElementById("path");
const tryButton = document.getElementById("try");
const resetButton = document.getElementById("reset");
const nextButton = document.getElementById("next");
const stageHost = document.getElementById("stage");

let stage;
try {
  stage = createStage(stageHost);
} catch {
  prompt.textContent = "This room needs WebGL, which this browser did not start.";
}
let cleared = load();
let room = rooms[0];
let student = room.start.slice();
let outcome = null;

if (stage) {
  stage.onStudent = (vector) => {
    student = clampArrow(vector);
  };
}

function load() {
  try {
    const saved = JSON.parse(localStorage.getItem(KEY) || "[]");
    return Array.isArray(saved) ? saved.filter((id) => rooms.some((item) => item.id === id)) : [];
  } catch {
    return [];
  }
}

function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(cleared));
  } catch {
    // A private window may refuse storage. The room still plays.
  }
}

function indexOf(id) {
  return rooms.findIndex((item) => item.id === id);
}

function canOpen(item) {
  const index = indexOf(item.id);
  return index === 0 || cleared.includes(rooms[index - 1].id);
}

function roomFromHash() {
  const id = location.hash.replace(/^#\/?/, "");
  return rooms.find((item) => item.id === id) || null;
}

function paintPath() {
  path.replaceChildren();
  rooms.forEach((item, index) => {
    const li = document.createElement("li");
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = String(index + 1);
    button.title = item.title;
    button.setAttribute("aria-label", `${item.title}${cleared.includes(item.id) ? ", done" : ""}`);
    const open = canOpen(item);
    button.disabled = !open;
    if (item.id === room.id) button.setAttribute("aria-current", "step");
    if (cleared.includes(item.id)) button.dataset.state = "done";
    button.addEventListener("click", () => openRoom(item.id, true));
    li.appendChild(button);
    path.appendChild(li);
  });
}

function paintCopy() {
  const index = indexOf(room.id);
  const finished = cleared.length === rooms.length;
  kicker.textContent = finished && room.id === "joint"
    ? "Arrows · complete"
    : `Arrows · ${index + 1} of ${rooms.length}`;
  title.textContent = room.title;
  prompt.textContent = room.prompt;
  const showResult = outcome !== null;
  feedback.hidden = !showResult;
  caveat.hidden = !(showResult && outcome.ok);
  if (showResult && outcome.ok) {
    feedback.textContent = room.done;
    feedback.className = "";
    caveat.textContent = room.caveat;
  } else if (showResult) {
    feedback.className = "sand";
    feedback.textContent = room.goal.type === "reach"
      ? "The point missed the ring."
      : `The point still has a push. What is left has length ${outcome.leftover.toFixed(2)}.`;
  } else {
    feedback.textContent = "";
  }
  const last = index === rooms.length - 1;
  const earned = cleared.includes(room.id);
  nextButton.hidden = last || !earned;
  tryButton.disabled = false;
  resetButton.disabled = false;
}

function present() {
  outcome = null;
  student = clampArrow(room.start);
  stage.load(room, student);
  stage.setStudent(student);
  paintPath();
  paintCopy();
  stage.element.setAttribute("aria-label", room.prompt);
}

function openRoom(id, push) {
  const next = rooms.find((item) => item.id === id);
  if (!next || !canOpen(next)) return;
  room = next;
  const hash = `#/${id}`;
  if (push) {
    if (location.hash !== hash) location.hash = hash;
  } else if (location.hash !== hash) {
    history.replaceState(null, "", hash);
  }
  present();
}

function finishTry(result) {
  outcome = result;
  if (result.ok && !cleared.includes(room.id)) {
    cleared = cleared.concat(room.id);
    save();
  }
  paintPath();
  paintCopy();
  if (result.ok && !nextButton.hidden) nextButton.focus();
}

function onTry() {
  if (stage.isFlying()) return;
  const vector = clampArrow(student);
  student = vector;
  const result = judge(room.goal, room.fixed, vector);
  stage.showLeftover(room.goal.type === "hold" && !result.ok ? result.force : null);
  const seconds = room.goal.type === "reach" ? room.goal.seconds : FLIGHT;
  const stop = (position) => {
    if (!result.ok || room.goal.type !== "reach") return false;
    const [x, y, z] = room.goal.center;
    const dx = position[0] - x;
    const dy = position[1] - y;
    const dz = position[2] - z;
    return Math.hypot(dx, dy, dz) <= room.goal.radius;
  };
  if (result.ok && room.goal.type === "hold") {
    stage.place([0, 0, 0]);
    finishTry(result);
    return;
  }
  tryButton.disabled = true;
  stage.fly(result.force, seconds, stop, () => finishTry(result));
}

function onReset() {
  present();
  stageHost.focus();
}

function onKey(event) {
  if (event.target instanceof HTMLButtonElement) return;
  const step = event.shiftKey ? 0.1 : 0.08;
  const bind = {
    ArrowRight: [step, 0, 0],
    ArrowLeft: [-step, 0, 0],
    ArrowUp: [0, step, 0],
    ArrowDown: [0, -step, 0],
  };
  if (event.shiftKey && (event.key === "ArrowUp" || event.key === "ArrowDown")) {
    bind.ArrowUp = [0, 0, step];
    bind.ArrowDown = [0, 0, -step];
  }
  const move = bind[event.key];
  if (!move) return;
  event.preventDefault();
  stage.nudge(move[0], move[1], move[2]);
}

if (stage) {
  tryButton.addEventListener("click", onTry);
  resetButton.addEventListener("click", onReset);
  nextButton.addEventListener("click", () => {
    const index = indexOf(room.id);
    if (rooms[index + 1]) openRoom(rooms[index + 1].id, true);
  });
  window.addEventListener("hashchange", () => {
    const fromHash = roomFromHash();
    if (fromHash && canOpen(fromHash) && fromHash.id !== room.id) openRoom(fromHash.id, false);
  });
  window.addEventListener("keydown", onKey);

  const requested = roomFromHash();
  if (requested && canOpen(requested)) openRoom(requested.id, false);
  else openRoom(rooms[0].id, false);
}
