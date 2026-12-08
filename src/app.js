import { constrain, HOLD, judge } from "./balance.js";
import { chapters, rooms } from "./rooms.js";
import { createStage } from "./stage.js";

const KEY = "studio-arrows-cleared";
const FLIGHT = 1.6;

const kicker = document.getElementById("kicker");
const place = document.getElementById("place");
const title = document.getElementById("title");
const learn = document.getElementById("learn");
const prompt = document.getElementById("prompt");
const feedback = document.getElementById("feedback");
const caveat = document.getElementById("caveat");
const path = document.getElementById("path");
const chaptersNav = document.getElementById("chapters");
const tryButton = document.getElementById("try");
const resetButton = document.getElementById("reset");
const nextButton = document.getElementById("next");
const stageHost = document.getElementById("stage");
const hint = document.getElementById("hint");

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
    student = vector.slice();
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

function chapterRooms(id) {
  return rooms.filter((item) => item.chapter === id);
}

function frontier(id) {
  const list = chapterRooms(id);
  let pick = list[0];
  for (const item of list) {
    if (!canOpen(item)) break;
    pick = item;
  }
  return pick;
}

function roomFromHash() {
  const id = location.hash.replace(/^#\/?/, "");
  return rooms.find((item) => item.id === id) || null;
}

function paintChapters() {
  chaptersNav.replaceChildren();
  for (const chapter of chapters) {
    const button = document.createElement("button");
    button.type = "button";
    button.textContent = chapter.title;
    const first = rooms.find((item) => item.chapter === chapter.id);
    const open = canOpen(first);
    button.disabled = !open;
    if (!open) button.title = "Clear the previous rooms to open this chapter.";
    if (room.chapter === chapter.id) button.setAttribute("aria-current", "page");
    button.addEventListener("click", () => {
      if (!open || room.chapter === chapter.id) return;
      openRoom(frontier(chapter.id).id, true);
    });
    chaptersNav.appendChild(button);
  }
}

function paintPath() {
  path.replaceChildren();
  chapterRooms(room.chapter).forEach((item, index) => {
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

function missLine(result) {
  const line = room.miss && room.miss[result.reason];
  if (line) return line;
  if (room.goal.type === "reach") return "The point missed the ring.";
  return `The point still has a push. What is left has length ${result.leftover.toFixed(2)}.`;
}

function paintCopy() {
  const list = chapterRooms(room.chapter);
  const index = list.findIndex((item) => item.id === room.id);
  const chapter = chapters.find((item) => item.id === room.chapter);
  const chapterDone = list.every((item) => cleared.includes(item.id));
  const onLast = list[list.length - 1].id === room.id;
  kicker.textContent = chapterDone && onLast
    ? `${chapter.title} · complete`
    : `${chapter.title} · ${index + 1} of ${list.length}`;
  document.title = `Studio · ${chapter.title}`;
  place.textContent = chapter.place;
  title.textContent = room.title;
  learn.textContent = room.learn;
  prompt.textContent = room.prompt;
  const handle = room.picture === "count" ? "The cyan handle moves the pile or the line." : "The cyan handle is the force you set.";
  hint.textContent = `${handle} Move it with the pointer, or click the view and use the arrow keys. Drag empty space to look around. Press Try.`;
  const showResult = outcome !== null;
  feedback.hidden = !showResult;
  caveat.hidden = !(showResult && outcome.ok);
  if (showResult && outcome.ok) {
    feedback.textContent = room.done;
    feedback.className = "";
    caveat.textContent = room.caveat;
  } else if (showResult) {
    feedback.className = "sand";
    feedback.textContent = missLine(outcome);
  } else {
    feedback.textContent = "";
  }
  const last = indexOf(room.id) === rooms.length - 1;
  const earned = cleared.includes(room.id);
  nextButton.hidden = last || !earned;
  tryButton.disabled = false;
  resetButton.disabled = false;
}

function present() {
  outcome = null;
  const next = constrain(room.start, room);
  student = next || room.start.slice();
  stage.load(room, student);
  stage.setStudent(student);
  paintChapters();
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
  paintChapters();
  paintPath();
  paintCopy();
  if (result.ok && !nextButton.hidden) nextButton.focus();
  else if (!result.ok && room.goal.type === "count") stageHost.focus();
}

function keepsStill(result) {
  const type = room.goal.type;
  if (type === "count") return true;
  return result.ok && (type === "hold" || type === "aim" || type === "form" || type === "section");
}

function sandForce(result) {
  if (room.goal.type === "reach" || room.goal.type === "count") return null;
  const type = room.goal.type;
  if (result.ok && (type === "hold" || type === "aim" || type === "form" || type === "section")) return null;
  if (result.leftover <= HOLD) return null;
  return result.force;
}

function onTry() {
  if (stage.isFlying()) return;
  const next = constrain(student, room);
  if (next) student = next;
  stage.setStudent(student);
  const result = judge(room.goal, room.fixed, student);
  stage.showLeftover(sandForce(result));
  stage.showMembers(room.goal.type === "form" ? result.members : null);
  const seconds = room.goal.type === "reach" ? room.goal.seconds : FLIGHT;
  const stop = (position) => {
    if (!result.ok || room.goal.type !== "reach") return false;
    const [x, y, z] = room.goal.center;
    const dx = position[0] - x;
    const dy = position[1] - y;
    const dz = position[2] - z;
    return Math.hypot(dx, dy, dz) <= room.goal.radius;
  };
  if (keepsStill(result)) {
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
    if (fromHash && canOpen(fromHash)) {
      if (fromHash.id !== room.id) openRoom(fromHash.id, false);
      return;
    }
    openRoom(room.id, false);
  });
  window.addEventListener("keydown", onKey);

  const requested = roomFromHash();
  if (requested && canOpen(requested)) openRoom(requested.id, false);
  else openRoom(rooms[0].id, false);
}
