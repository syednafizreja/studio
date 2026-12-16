/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Theme, help, first-visit notes, install, and the record mirror. */

import { RECOMMENDED_PATH } from "../learn/path.js";
import { downloadBundle, hydrate, readRecord, writeRecord } from "../learn/record.js";
import { mountSiteChrome } from "./chrome.js";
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
  button.textContent = night ? "Switch to light theme" : "Switch to dark theme";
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
  const parked = doc.getElementById("welcome");
  if (parked) parked.remove();
  if (store && store.getItem(WELCOME_KEY) === "seen") return;
  let tip = null;
  const close = () => {
    if (store) store.setItem(WELCOME_KEY, "seen");
    if (tip) tip.remove();
  };
  const show = () => {
    if (tip || (store && store.getItem(WELCOME_KEY) === "seen")) return;
    tip = doc.createElement("aside");
    tip.id = "welcome";
    tip.className = "welcome-tip";
    tip.setAttribute("role", "status");
    const text = doc.createElement("p");
    text.textContent = "Start the lessons in Course 01. Your place stays in this browser.";
    const dismiss = doc.createElement("button");
    dismiss.type = "button";
    dismiss.textContent = "Got it";
    dismiss.addEventListener("click", close);
    tip.append(text, dismiss);
    doc.body.append(tip);
  };
  const arm = (node, type) => {
    if (!node) return;
    node.addEventListener(type, show, { once: true });
  };
  arm(doc.getElementById("beam-load"), "input");
  doc.querySelectorAll("#beam-instrument [data-plate]").forEach((button) => arm(button, "click"));
  doc.addEventListener("keydown", (event) => {
    if (event.key === "Escape") close();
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
  file.className = "record-file";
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
  const opener = doc.createElement("button");
  opener.type = "button";
  opener.className = "record-open";
  opener.textContent = "Open a saved record";
  opener.addEventListener("click", () => file.click());
  label.append(input);
  host.append(label, button, opener, file);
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
  mountSiteChrome(doc);
}

if (typeof document !== "undefined") bootShell();
