/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Theme, help, first-visit notes, install, and the record mirror. */

import { RECOMMENDED_PATH } from "../learn/path.js";
import { downloadBundle, hydrate, readRecord, writeRecord } from "../learn/record.js";
import { helpDrawer, pathList } from "./widgets.js";

const THEME_KEY = "academy-theme";
const WELCOME_KEY = "academy-welcome";

function storage() {
  try {
    return window.localStorage;
  } catch {
    return null;
  }
}

function siteRoot() {
  return new URL("../../", import.meta.url);
}

function tools(doc) {
  const existing = doc.getElementById("chrome-tools");
  if (existing) return existing;
  const header = doc.querySelector("header");
  if (!header) return doc.body;
  const slot = doc.createElement("div");
  slot.id = "chrome-tools";
  slot.className = "chrome-tools";
  header.append(slot);
  return slot;
}

function appliedTheme(doc) {
  const explicit = doc.documentElement.dataset.theme;
  if (explicit === "light" || explicit === "night") return explicit;
  return window.matchMedia("(prefers-color-scheme: dark)").matches ? "night" : "light";
}

function paintThemeButton(button, doc) {
  const night = appliedTheme(doc) === "night";
  button.textContent = night ? "Light page" : "Dark page";
  button.setAttribute("aria-pressed", night ? "true" : "false");
}

export function mountTheme(doc = document) {
  const store = storage();
  const saved = store ? store.getItem(THEME_KEY) : "";
  if (saved === "light" || saved === "night") doc.documentElement.dataset.theme = saved;
  const button = doc.createElement("button");
  button.type = "button";
  button.className = "theme-toggle";
  paintThemeButton(button, doc);
  button.addEventListener("click", () => {
    const next = appliedTheme(doc) === "night" ? "light" : "night";
    doc.documentElement.dataset.theme = next;
    paintThemeButton(button, doc);
    if (store) store.setItem(THEME_KEY, next);
  });
  const query = window.matchMedia("(prefers-color-scheme: dark)");
  query.addEventListener("change", () => {
    if (!doc.documentElement.dataset.theme) paintThemeButton(button, doc);
  });
  tools(doc).append(button);
}

export function mountHelp(doc = document) {
  tools(doc).append(helpDrawer());
}

export function mountWelcome(doc = document) {
  if (!doc.body || doc.body.dataset.welcome !== "1") return;
  const store = storage();
  const steps = [
    "The Academy is a set of free pages. Studio is the picture of a force. The courses calculate the same ideas. Studio does not replace the lessons.",
    "The recommended path starts with Studio chapter 1, then Course 01. A later chapter does not finish a pathway.",
    "The record stays on this device. You can download it and open it on another device. A card is a personal learning record, not a certificate.",
  ];
  let dialog = doc.getElementById("welcome");
  if (store && store.getItem(WELCOME_KEY) === "seen") {
    if (dialog) dialog.remove();
    return;
  }
  if (!dialog) {
    dialog = doc.createElement("aside");
    dialog.id = "welcome";
    dialog.className = "welcome";
    dialog.setAttribute("aria-labelledby", "welcome-title");
    const title = doc.createElement("p");
    title.id = "welcome-title";
    title.className = "welcome-title";
    title.textContent = "How to begin";
    const text = doc.createElement("p");
    text.id = "welcome-text";
    text.textContent = steps[0];
    const actions = doc.createElement("p");
    actions.className = "welcome-actions";
    const next = doc.createElement("button");
    next.type = "button";
    next.dataset.welcome = "next";
    next.textContent = "Next";
    const skip = doc.createElement("button");
    skip.type = "button";
    skip.dataset.welcome = "skip";
    skip.textContent = "Skip";
    actions.append(next, skip);
    dialog.append(title, text, actions);
    const main = doc.querySelector("main");
    if (main) main.prepend(dialog);
    else doc.body.append(dialog);
  }
  const text = dialog.querySelector("#welcome-text") || dialog.querySelector("p:not(.welcome-title):not(.welcome-actions)");
  const next = dialog.querySelector("[data-welcome='next']");
  const skip = dialog.querySelector("[data-welcome='skip']");
  if (!text || !next || !skip) return;
  let index = 0;
  const close = () => {
    if (store) store.setItem(WELCOME_KEY, "seen");
    dialog.remove();
  };
  next.addEventListener("click", () => {
    index += 1;
    if (index >= steps.length) close();
    else {
      text.textContent = steps[index];
      if (index === steps.length - 1) next.textContent = "Done";
    }
  });
  skip.addEventListener("click", close);
  doc.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && dialog.isConnected) close();
  });
}

export function mountPath(doc = document) {
  const host = doc.getElementById("start-here");
  if (!host || host.childElementCount) return;
  host.append(pathList(RECOMMENDED_PATH, siteRoot()));
}

export function mountInstall(doc = document) {
  const button = doc.createElement("button");
  button.type = "button";
  button.className = "install-app";
  button.hidden = true;
  button.textContent = "Install this page";
  button.setAttribute("aria-label", "Install this page");
  let prompt = null;
  window.addEventListener("beforeinstallprompt", (event) => {
    event.preventDefault();
    prompt = event;
    button.hidden = false;
  });
  button.addEventListener("click", async () => {
    if (!prompt) return;
    prompt.prompt();
    await prompt.userChoice;
    button.hidden = true;
    prompt = null;
  });
  tools(doc).append(button);
}

export function mountWorker() {
  if (!("serviceWorker" in navigator)) return;
  const root = siteRoot();
  const script = new URL("sw.js", root);
  navigator.serviceWorker.register(script, { scope: new URL("./", root).pathname }).catch(() => {});
}

export function mountRecordNote(doc = document) {
  const note = doc.getElementById("storage-note");
  const store = storage();
  if (!store) {
    if (note) note.textContent = "Storage is limited to this visit. The page still works.";
    return;
  }
  hydrate(store).then((state) => {
    if (note && state.limited) note.textContent = "Storage is limited to this browser. You can still download the record if the browser allows it.";
  });
}

export function mountNameAndExport(doc = document) {
  const host = doc.getElementById("record-tools");
  const store = storage();
  if (!host || !store) return;
  const record = readRecord(store);
  const label = doc.createElement("label");
  label.textContent = "Name on your record";
  const input = doc.createElement("input");
  input.type = "text";
  input.maxLength = 80;
  input.value = record.name;
  input.addEventListener("change", () => {
    writeRecord(store, { ...readRecord(store), name: input.value });
  });
  const button = doc.createElement("button");
  button.type = "button";
  button.textContent = "Download record";
  button.addEventListener("click", () => downloadBundle(store));
  const file = doc.createElement("input");
  file.type = "file";
  file.accept = "application/json";
  file.setAttribute("aria-label", "Open a saved record");
  file.addEventListener("change", async () => {
    const chosen = file.files && file.files[0];
    if (!chosen) return;
    const { importBundle, queueMirror } = await import("../learn/record.js");
    const payload = JSON.parse(await chosen.text());
    importBundle(store, payload);
    queueMirror(store);
    host.append(message("Record opened on this device. It is still not a certificate."));
  });
  label.append(input);
  host.append(label, button, file);
}

function message(text) {
  const node = document.createElement("p");
  node.textContent = text;
  return node;
}

export function bootShell(doc = document) {
  mountTheme(doc);
  mountHelp(doc);
  mountWelcome(doc);
  mountPath(doc);
  mountInstall(doc);
  mountWorker();
  mountRecordNote(doc);
  mountNameAndExport(doc);
}

if (typeof document !== "undefined") bootShell();
