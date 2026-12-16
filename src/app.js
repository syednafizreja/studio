import { constrain, HOLD, judge } from "./balance.js";
import { CHAPTER_CHECKS, explainTry, hintAt, liveReadout } from "./learn/explain.js";
import { STUDIO_DIAGNOSTIC, STUDIO_SKIP_IDS, gradeDiagnostic } from "./learn/diagnostic.js";
import {
  addSkip,
  cardModel,
  noteCheck,
  queueMirror,
  readRecord,
  readStudioIds,
  recordHash,
  rememberStudioClear,
  writeRecord,
} from "./learn/record.js";
import { chapters, rooms } from "./rooms.js";
import { createStage } from "./stage.js";
import { downloadCard, fillFeedback, fillReadout, fillVerification } from "./ui/widgets.js";

const KEY = "studio-arrows-cleared";
const TOUR_KEY = "academy-studio-tour";
const DIAGNOSTIC_KEY = "academy-diagnostic-studio";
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
const hintButton = document.getElementById("hint-next");
const hintText = document.getElementById("hint-text");
const stageHost = document.getElementById("stage");
const hint = document.getElementById("hint");
const readout = document.getElementById("readout");
const verification = document.getElementById("verification-body");
const equationButton = document.getElementById("show-equation");
const exampleButton = document.getElementById("show-example");
const equation = document.getElementById("equation");
const example = document.getElementById("example");
const formal = document.getElementById("formal");
const chapterButton = document.getElementById("chapter-check");
const cardButton = document.getElementById("card");
const storageNote = document.getElementById("storage-note");
const tour = document.getElementById("tour");
const diagnostic = document.getElementById("diagnostic");

let stage = null;
try {
  stage = createStage(stageHost);
} catch {
  prompt.textContent = "This room needs WebGL, which this browser did not start. The numbers below still run the same check.";
}
let cleared = load();
let skips = loadSkips();
let room = rooms[0];
let student = room.start.slice();
let outcome = null;
let hintLevel = -1;

if (stage) {
  stage.onStudent = (vector) => {
    student = vector.slice();
    paintReadout();
  };
}

function browserStore() {
  return window.localStorage;
}

function load() {
  try {
    return readStudioIds(browserStore()).filter((id) => rooms.some((item) => item.id === id));
  } catch {
    return [];
  }
}

function loadSkips() {
  try {
    return readRecord(browserStore()).skips.filter((id) => rooms.some((item) => item.id === id));
  } catch {
    return [];
  }
}

function save(roomId, result) {
  try {
    if (roomId) rememberStudioClear(browserStore(), cleared, roomId);
    else browserStore().setItem(KEY, JSON.stringify(cleared));
    if (result) {
      writeRecord(browserStore(), noteCheck(readRecord(browserStore()), {
        id: room.id,
        at: Date.now(),
        ok: Boolean(result.ok),
        residual: result.leftover,
        tolerance: room.check.tolerance,
      }));
    }
    queueMirror(browserStore());
  } catch {
    if (storageNote) storageNote.textContent = "Storage is limited to this browser. The room still plays.";
  }
}

function indexOf(id) {
  return rooms.findIndex((item) => item.id === id);
}

function opened(id) {
  return cleared.includes(id) || skips.includes(id);
}

function canOpen(item) {
  const index = indexOf(item.id);
  return index === 0 || opened(rooms[index - 1].id);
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

function statusWord(item) {
  if (cleared.includes(item.id)) return "Cleared";
  if (skips.includes(item.id)) return "Skipped";
  if (!canOpen(item)) return "Locked";
  if (item.id === room.id) return "Current";
  return "Open";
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
    const word = statusWord(item);
    button.textContent = String(index + 1);
    button.title = `${item.title}. ${word}`;
    button.setAttribute("aria-label", `${item.title}, ${word}`);
    const open = canOpen(item);
    button.disabled = !open;
    if (item.id === room.id) button.setAttribute("aria-current", "step");
    if (cleared.includes(item.id)) button.dataset.state = "done";
    if (skips.includes(item.id) && !cleared.includes(item.id)) button.dataset.state = "skipped";
    button.addEventListener("click", () => openRoom(item.id, true));
    li.appendChild(button);
    path.appendChild(li);
  });
}

function paintReadout() {
  if (!readout) return;
  fillReadout(readout, liveReadout(room, student));
}

function reducedMotion() {
  return window.matchMedia("(prefers-reduced-motion: reduce)").matches;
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
  const handle = room.picture === "count" ? "The blue handle moves the pile or the line." : "The blue handle is the force you set. The word Yours names it.";
  hint.textContent = `${handle} Move it with the pointer, the buttons, or the arrow keys. Drag empty space to look around. Press Try.`;
  const showResult = outcome !== null;
  feedback.hidden = !showResult;
  caveat.hidden = !(showResult && outcome.ok);
  formal.hidden = !(showResult && outcome.ok);
  if (showResult) {
    const told = explainTry(room, outcome, student);
    fillFeedback(feedback, told);
    fillVerification(verification, told);
    caveat.textContent = outcome.ok ? room.caveat : "";
    formal.textContent = outcome.ok ? room.statement : "";
  } else {
    feedback.textContent = "";
    formal.textContent = "";
    fillVerification(verification, {
      condition: room.check.condition,
      residualText: "Press Try.",
      residual: null,
      tolerance: room.check.tolerance,
    });
  }
  const last = indexOf(room.id) === rooms.length - 1;
  const earned = cleared.includes(room.id);
  nextButton.hidden = last || !earned;
  tryButton.disabled = false;
  resetButton.disabled = false;
  equationButton.hidden = !room.check.equation;
  exampleButton.hidden = !room.example;
  equation.hidden = true;
  example.hidden = true;
  equation.textContent = room.check.equation;
  example.textContent = room.example;
  chapterButton.hidden = !(chapterDone && onLast);
  cardButton.hidden = !chapterDone;
  paintReadout();
  if (stageHost) stageHost.setAttribute("aria-describedby", "readout");
}

function present() {
  outcome = null;
  hintLevel = -1;
  hintText.textContent = "";
  const next = constrain(room.start, room);
  student = (next || room.start).slice();
  if (stage) {
    stage.load(room, student);
    stage.setStudent(student);
  }
  paintChapters();
  paintPath();
  paintCopy();
  if (stage) stage.element.setAttribute("aria-label", room.prompt);
  else stageHost.setAttribute("aria-label", room.prompt);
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
  if (room.id === "push") showTour();
}

function finishTry(result) {
  outcome = result;
  if (result.ok && !cleared.includes(room.id)) cleared = cleared.concat(room.id);
  save(result.ok ? room.id : null, result);
  paintChapters();
  paintPath();
  paintCopy();
  feedback.focus();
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
  if (stage && stage.isFlying()) return;
  const next = constrain(student, room);
  if (next) student = next;
  if (stage) stage.setStudent(student);
  const result = judge(room.goal, room.fixed, student);
  if (stage) {
    stage.showLeftover(sandForce(result));
    stage.showMembers(room.goal.type === "form" ? result.members : null);
  }
  const seconds = room.goal.type === "reach" ? room.goal.seconds : FLIGHT;
  const stop = (position) => {
    if (!result.ok || room.goal.type !== "reach") return false;
    const [x, y, z] = room.goal.center;
    const dx = position[0] - x;
    const dy = position[1] - y;
    const dz = position[2] - z;
    return Math.hypot(dx, dy, dz) <= room.goal.radius;
  };
  if (!stage || keepsStill(result) || reducedMotion()) {
    if (stage) stage.place([0, 0, 0]);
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

function nudgeBy(dx, dy, dz) {
  if (stage && stage.isFlying()) return;
  if (stage) stage.nudge(dx, dy, dz);
  else {
    const next = constrain([student[0] + dx, student[1] + dy, student[2] + dz], room);
    student = (next || student).slice();
    paintReadout();
  }
}

function onKey(event) {
  if (event.target instanceof HTMLButtonElement || event.target instanceof HTMLInputElement) return;
  if (event.target instanceof HTMLTextAreaElement) return;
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
  nudgeBy(move[0], move[1], move[2]);
}

function showTour() {
  if (!tour || localStorage.getItem(TOUR_KEY) === "seen") return;
  tour.hidden = false;
}

function showDiagnostic() {
  if (!diagnostic) return;
  diagnostic.hidden = false;
}

function cardFor(title) {
  const record = readRecord(browserStore());
  const model = cardModel({
    name: record.name,
    date: new Date().toISOString().slice(0, 10),
    title,
    hash: recordHash(record, cleared),
  });
  downloadCard(model);
}

tryButton.addEventListener("click", onTry);
resetButton.addEventListener("click", onReset);
nextButton.addEventListener("click", () => {
  const index = indexOf(room.id);
  if (rooms[index + 1]) openRoom(rooms[index + 1].id, true);
});
hintButton.addEventListener("click", () => {
  hintLevel += 1;
  const hintState = hintAt(room, hintLevel);
  hintLevel = hintState.index;
  hintText.textContent = hintState.last
    ? `${hintState.text} That is the last hint.`
    : hintState.text;
});
equationButton.addEventListener("click", () => {
  equation.hidden = !equation.hidden;
});
exampleButton.addEventListener("click", () => {
  example.hidden = !example.hidden;
});
chapterButton.addEventListener("click", () => {
  const check = CHAPTER_CHECKS[room.chapter];
  if (!check) return;
  const result = judge(check.goal, check.fixed, check.student);
  const told = explainTry({ ...room, check: { ...room.check, condition: check.prompt } }, result, check.student);
  fillFeedback(feedback, { ...told, text: `${check.title} ${told.ok ? "Passed." : "Did not pass."} ${told.text}` });
  feedback.hidden = false;
  fillVerification(verification, told);
  try {
    writeRecord(browserStore(), noteCheck(readRecord(browserStore()), {
      id: check.id,
      at: Date.now(),
      ok: result.ok,
      residual: result.leftover,
      tolerance: room.check.tolerance,
    }));
    queueMirror(browserStore());
  } catch {
    if (storageNote) storageNote.textContent = "Storage is limited to this browser.";
  }
  feedback.focus();
});
cardButton.addEventListener("click", () => {
  const chapter = chapters.find((item) => item.id === room.chapter);
  const title = cleared.length === rooms.length
    ? "All forty Studio rooms"
    : `Studio chapter. ${chapter.title}`;
  cardFor(title);
});
document.querySelectorAll("[data-nudge]").forEach((button) => {
  button.addEventListener("click", () => {
    const [dx, dy, dz] = button.dataset.nudge.split(",").map(Number);
    nudgeBy(dx, dy, dz);
  });
});
if (tour) {
  document.getElementById("tour-close").addEventListener("click", () => {
    localStorage.setItem(TOUR_KEY, "seen");
    tour.hidden = true;
    stageHost.focus();
  });
}
if (diagnostic) {
  const form = document.getElementById("diagnostic-form");
  document.getElementById("diagnostic-close").addEventListener("click", () => {
    localStorage.setItem(DIAGNOSTIC_KEY, "seen");
    diagnostic.hidden = true;
  });
  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const answers = {};
    for (const item of STUDIO_DIAGNOSTIC) {
      const chosen = form.querySelector(`input[name="${item.id}"]:checked`);
      answers[item.id] = chosen ? chosen.value : "";
    }
    const graded = gradeDiagnostic(STUDIO_DIAGNOSTIC, answers);
    const status = document.getElementById("diagnostic-status");
    if (graded.every((item) => item.ok)) {
      skips = [...new Set(skips.concat(STUDIO_SKIP_IDS))];
      writeRecord(browserStore(), addSkip(readRecord(browserStore()), STUDIO_SKIP_IDS));
      queueMirror(browserStore());
      localStorage.setItem(DIAGNOSTIC_KEY, "seen");
      status.textContent = "The opening rooms are recorded as skipped, not cleared. The next room is open.";
      paintChapters();
      paintPath();
    } else {
      const line = graded.filter((item) => !item.ok).map((item) => `${item.id} residual ${item.residual}`).join(". ");
      status.textContent = `Not skipped. ${line}.`;
    }
  });
}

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
document.getElementById("diagnostic-open")?.addEventListener("click", showDiagnostic);
