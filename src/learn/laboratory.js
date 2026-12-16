/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Shared laboratory bench. It moves existing nodes.
   It does not change a calculation, an identifier, or a progress key. */

import { LABS, courseFromPath } from "./map.js";
import { relocateCourseBar } from "./reading.js";
import { mountSiteChrome } from "../ui/chrome.js";

export function classTokens(el) {
  if (!el) return [];
  if (el.classList && typeof el.classList.forEach === "function") {
    const names = [];
    el.classList.forEach((name) => names.push(name));
    return names;
  }
  return String(el.className || "").split(/\s+/).filter(Boolean);
}

export function isLaboratoryBody(className, dataset) {
  const classes = String(className || "").split(/\s+/);
  const data = dataset || {};
  return classes.includes("lab") || Boolean(data.lab) || data.lesson === "lab";
}

export function regionOf(el) {
  if (!el || (el.nodeType != null && el.nodeType !== 1)) return "skip";
  const tag = String(el.tagName || "").toLowerCase();
  const names = classTokens(el);
  const has = (name) => names.includes(name);
  const id = el.id || "";
  if (has("kicker") || tag === "h1" || has("stand")) return "identity";
  if (has("callout")) return "limit";
  if (has("lab-layout") || has("svg-lab") || has("view-wrap") || tag === "svg" || tag === "canvas" || tag === "table") return "stage";
  if (
    has("controls") || has("lab-grid") || has("presets") || has("view-switch")
    || has("orbit-keys") || has("row-buttons") || has("drag-strip")
    || tag === "label" || tag === "fieldset" || tag === "form" || tag === "select"
    || tag === "input" || tag === "textarea" || tag === "button"
  ) return "control";
  if (id === "readout" || has("step-readout")) return "readout";
  return "rest";
}

export function laboratoryPlan(nodes) {
  const placed = nodes.map((node, index) => ({ index, region: regionOf(node) }));
  const pick = (region) => placed.filter((item) => item.region === region).map((item) => item.index);
  const stage = pick("stage");
  const control = pick("control");
  const readout = pick("readout");
  const instrument = [...stage, ...control, ...readout];
  const first = instrument.length ? Math.min(...instrument) : Infinity;
  const last = instrument.length ? Math.max(...instrument) : -1;
  const before = [];
  const notes = [];
  const after = [];
  for (const item of placed) {
    if (item.region !== "rest") continue;
    if (item.index < first) before.push(item.index);
    else if (item.index > last) after.push(item.index);
    else notes.push(item.index);
  }
  return {
    identity: pick("identity"),
    limit: pick("limit"),
    before,
    stage,
    control,
    notes,
    readout,
    after,
    mount: instrument.length > 0,
  };
}

export function mediumFromFlags({ svg = false, canvas = false, webgl = false, table = false } = {}) {
  if (webgl && svg) return "SVG and WebGL";
  if (webgl) return "WebGL";
  if (canvas) return "Canvas";
  if (svg) return "SVG";
  if (table) return "Table";
  return "";
}

export function laboratoryPlace(pathname, labs = LABS) {
  const path = String(pathname || "").replace(/\\/g, "/");
  const file = path.split("/").filter(Boolean).pop() || "";
  const course = courseFromPath(path);
  if (!course || !file) return null;
  const own = labs.filter((item) => item.courseId === course.id);
  const index = own.findIndex((item) => String(item.href).endsWith(`/${file}`));
  return {
    id: course.id,
    short: course.short,
    title: course.title,
    index,
    count: own.length,
    laboratory: index >= 0 ? own[index].title : "",
    previous: index > 0 ? own[index - 1] : null,
    next: index >= 0 && index < own.length - 1 ? own[index + 1] : null,
  };
}

export function sequenceFromLinks(links, currentHref) {
  const fileOf = (href) => String(href || "").split("?")[0].split("/").pop();
  const current = fileOf(currentHref);
  const index = links.findIndex((link) => fileOf(link.href) === current);
  if (index < 0) return { index: -1, count: links.length, previous: null, next: null };
  return {
    index,
    count: links.length,
    previous: index > 0 ? links[index - 1] : null,
    next: index < links.length - 1 ? links[index + 1] : null,
  };
}

const openedControl = new WeakMap();

function controlFields(inputs) {
  return [...inputs].filter((input) => {
    const type = String(input.type || "").toLowerCase();
    const tag = String(input.tagName || "").toUpperCase();
    return tag !== "BUTTON" && type !== "button" && type !== "submit" && type !== "reset";
  });
}

export function captureControls(inputs) {
  for (const input of controlFields(inputs)) {
    const type = String(input.type || "").toLowerCase();
    const tag = String(input.tagName || "").toUpperCase();
    if (type === "checkbox" || type === "radio") openedControl.set(input, Boolean(input.checked));
    else if (tag === "SELECT") openedControl.set(input, input.selectedIndex);
    else openedControl.set(input, input.value);
  }
}

export function restoreControls(inputs) {
  const fields = controlFields(inputs);
  for (const input of fields) {
    const type = String(input.type || "").toLowerCase();
    const tag = String(input.tagName || "").toUpperCase();
    const saved = openedControl.has(input) ? openedControl.get(input) : undefined;
    if (saved !== undefined && (type === "checkbox" || type === "radio")) input.checked = saved;
    else if (saved !== undefined && tag === "SELECT") input.selectedIndex = saved;
    else if (saved !== undefined) input.value = saved;
    else if (type === "checkbox" || type === "radio") input.checked = input.defaultChecked;
    else if (tag === "SELECT") {
      const options = [...(input.options || [])];
      const chosen = options.findIndex((option) => option.defaultSelected);
      options.forEach((option, index) => {
        option.selected = chosen >= 0 ? index === chosen : index === 0;
      });
    } else if ("defaultValue" in input) input.value = input.defaultValue;
  }
  for (const input of fields) {
    input.dispatchEvent(new Event("input", { bubbles: true }));
    input.dispatchEvent(new Event("change", { bubbles: true }));
  }
  return fields.length;
}

export function parameterLabel(nodes) {
  const tags = nodes.map((node) => String(node.tagName || "").toLowerCase());
  const names = nodes.flatMap((node) => classTokens(node));
  const asks = tags.some((tag) => tag === "label" || tag === "input" || tag === "select" || tag === "textarea" || tag === "fieldset" || tag === "form");
  const grouped = names.some((name) => name === "controls" || name === "lab-grid" || name === "drag-strip");
  return asks || grouped ? "Parameters" : "";
}

function take(children, indexes) {
  return indexes.map((index) => children[index]);
}

export function ensureSkipTarget(doc) {
  const main = doc?.getElementById?.("main");
  if (!main || main.hasAttribute?.("tabindex")) return;
  main.tabIndex = -1;
}

export function verificationCopy(text) {
  if (!/residual/i.test(String(text || ""))) return "";
  return "The residual is the number this page already shows. The tolerance is the one stated on the page. This disclosure does not invent a second check.";
}

export function mountLaboratory(doc) {
  const body = doc?.body;
  if (!body || !isLaboratoryBody(body.className, body.dataset)) return false;
  mountSiteChrome(doc);
  relocateCourseBar(doc);
  ensureSkipTarget(doc);
  const sheet = doc.querySelector("article.sheet");
  if (!sheet) return false;
  if ([...sheet.children].some((el) => classTokens(el).includes("instrument"))) return false;
  const children = [...sheet.children].filter((el) => el.nodeType === 1);
  const plan = laboratoryPlan(children);
  if (!plan.mount) return false;
  if (doc.documentElement) doc.documentElement.dataset.surface = "laboratory";
  const medium = mediumFromFlags({
    svg: Boolean(doc.querySelector("svg")),
    canvas: Boolean(doc.querySelector("canvas")),
    webgl: Boolean(doc.querySelector("canvas.gl, #gl")),
    table: Boolean(doc.querySelector("table")),
  });

  const bench = doc.createElement("div");
  bench.className = "instrument";
  const stageNodes = take(children, plan.stage);
  const controlNodes = take(children, plan.control);
  const noteNodes = take(children, plan.notes);
  const readoutNodes = take(children, plan.readout);

  const leadNodes = take(children, plan.before);
  const limitNodes = take(children, plan.limit);
  if (leadNodes.length) {
    const lead = doc.createElement("div");
    lead.className = "instrument-lead";
    leadNodes.forEach((node) => lead.append(node));
    bench.append(lead);
  }
  let rail = null;
  if (controlNodes.length) {
    rail = doc.createElement("div");
    rail.className = "instrument-rail";
    const label = parameterLabel(controlNodes);
    if (label) {
      const heading = doc.createElement("p");
      heading.className = "instrument-kicker";
      heading.id = "laboratory-parameters";
      heading.textContent = label;
      rail.append(heading);
    }
    controlNodes.forEach((node) => rail.append(node));
    bench.append(rail);
    if (label) rail.setAttribute("aria-labelledby", "laboratory-parameters");
  }
  if (readoutNodes.length) {
    const readout = doc.createElement("div");
    readout.className = "instrument-readout";
    const heading = doc.createElement("p");
    heading.className = "instrument-kicker";
    heading.textContent = "Result";
    readout.append(heading);
    readoutNodes.forEach((node) => {
      if (!node.hasAttribute?.("aria-live")) node.setAttribute("aria-live", "polite");
      readout.append(node);
    });
    const note = verificationCopy(readout.textContent);
    if (note) {
      const details = doc.createElement("details");
      const summary = doc.createElement("summary");
      summary.textContent = "Verification details";
      const copy = doc.createElement("p");
      copy.textContent = note;
      details.append(summary, copy);
      readout.append(details);
    }
    bench.append(readout);
  }
  if (limitNodes.length) {
    const limit = doc.createElement("div");
    limit.className = "instrument-limit";
    const heading = doc.createElement("p");
    heading.className = "instrument-kicker";
    heading.textContent = "Limits";
    limit.append(heading, ...limitNodes);
    bench.append(limit);
  }
  if (stageNodes.length) {
    const stage = doc.createElement("div");
    stage.className = "instrument-stage";
    stageNodes.forEach((node) => stage.append(node));
    bench.append(stage);
  }
  if (noteNodes.length) {
    const notes = doc.createElement("div");
    notes.className = "instrument-note";
    noteNodes.forEach((node) => notes.append(node));
    bench.append(notes);
  }
  if (rail) {
    mirrorRanges(rail);
    addReset(doc, rail);
  }

  const identity = take(children, plan.identity);
  const kicker = identity.find((el) => classTokens(el).includes("kicker"));
  const title = identity.find((el) => String(el.tagName || "").toLowerCase() === "h1");
  const place = laboratoryPlace(doc.defaultView?.location?.pathname || "");
  const taught = pathSequence(doc);
  const sequence = taught || place;
  if (kicker && medium && !kicker.querySelector(".instrument-medium")) {
    const span = doc.createElement("span");
    span.className = "instrument-medium";
    span.textContent = medium;
    kicker.append(span);
  }
  if (kicker && sequence && sequence.index >= 0 && !kicker.querySelector(".instrument-index")) {
    const span = doc.createElement("span");
    span.className = "instrument-index";
    span.textContent = `${sequence.index + 1} of ${sequence.count}`;
    kicker.append(span);
  }
  const crumb = breadcrumb(doc, place, title ? title.textContent.trim() : "");
  if (crumb) identity.unshift(crumb);

  const pager = sequenceNav(doc, sequence);
  sheet.replaceChildren(
    ...identity,
    bench,
    ...(pager ? [pager] : []),
    ...take(children, plan.after),
  );
  return true;
}

function pathSequence(doc) {
  const links = [...doc.querySelectorAll("header nav[aria-label='Laboratories'] a")];
  if (links.length < 2) return null;
  const current = links.find((link) => link.getAttribute("aria-current") === "page");
  if (!current) return null;
  return sequenceFromLinks(links.map((link) => ({
    title: link.textContent.trim(),
    href: link.getAttribute("href"),
  })), current.getAttribute("href"));
}

function breadcrumb(doc, place, current) {
  const marks = [...doc.querySelectorAll("header.course-head a.mark")];
  if (!marks.length && !current) return null;
  const nav = doc.createElement("nav");
  nav.className = "lab-crumb";
  nav.setAttribute("aria-label", "Breadcrumb");
  const list = doc.createElement("ol");
  marks.forEach((mark, index) => {
    const item = doc.createElement("li");
    const link = doc.createElement("a");
    link.href = mark.getAttribute("href");
    const label = mark.textContent.trim();
    const home = index === 0 && /(?:^|\/)index\.html$/.test(mark.getAttribute("href") || "");
    link.textContent = home ? "Home" : place && index === 1 ? `${place.short}. ${place.title}` : label;
    item.append(link);
    list.append(item);
  });
  if (current) {
    const item = doc.createElement("li");
    item.setAttribute("aria-current", "page");
    item.textContent = current;
    list.append(item);
  }
  nav.append(list);
  return nav;
}

function sequenceNav(doc, place) {
  if (!place?.previous && !place?.next) return null;
  const nav = doc.createElement("nav");
  nav.className = "lab-pager";
  nav.setAttribute("aria-label", "Laboratory sequence");
  for (const [item, name] of [[place.previous, "Previous"], [place.next, "Next"]]) {
    if (!item) continue;
    const link = doc.createElement("a");
    link.href = String(item.href).split("/").pop();
    link.textContent = `${name}: ${item.title}`;
    nav.append(link);
  }
  return nav;
}

export function acceptTypedValue(raw, min, max) {
  if (typeof raw === "string" && raw.trim() === "") return null;
  const next = typeof raw === "number" ? raw : Number(String(raw).trim());
  if (!Number.isFinite(next)) return null;
  const lo = min === "" || min == null ? -Infinity : Number(min);
  const hi = max === "" || max == null ? Infinity : Number(max);
  if (Number.isFinite(lo) && next < lo) return null;
  if (Number.isFinite(hi) && next > hi) return null;
  return next;
}

function mirrorRanges(rail) {
  const doc = rail.ownerDocument;
  for (const range of rail.querySelectorAll("input[type='range']")) {
    if (range.dataset.sync) continue;
    range.dataset.sync = "1";
    const label = range.closest("label");
    const value = doc.createElement("span");
    value.className = "instrument-value";
    value.setAttribute("aria-hidden", "true");
    value.textContent = range.value;
    range.before(value);
    let number = label?.querySelector("input[type='number']") || null;
    if (!number) {
      number = doc.createElement("input");
      number.type = "number";
      number.className = "instrument-number";
      if (range.min !== "") number.min = range.min;
      if (range.max !== "") number.max = range.max;
      number.step = range.step || "any";
      number.value = range.value;
      const named = range.getAttribute("aria-label") || label?.textContent?.trim() || "Value";
      number.setAttribute("aria-label", named);
      range.after(number);
    }
    const write = () => {
      value.textContent = range.value;
      if (doc.activeElement !== number) number.value = range.value;
    };
    range.addEventListener("input", write);
    range.addEventListener("change", write);
    number.addEventListener("change", () => {
      const next = acceptTypedValue(number.value, range.min, range.max);
      if (next == null) {
        number.value = range.value;
        number.setAttribute("aria-invalid", "true");
        return;
      }
      number.removeAttribute("aria-invalid");
      range.value = String(next);
      range.dispatchEvent(new Event("input", { bubbles: true }));
      range.dispatchEvent(new Event("change", { bubbles: true }));
    });
  }
}

function addReset(doc, rail) {
  const fields = [...rail.querySelectorAll("input, select, textarea")];
  if (!fields.length) return;
  if ([...rail.querySelectorAll("button")].some((button) => /reset/i.test(button.textContent || ""))) return;
  captureControls(fields);
  const button = doc.createElement("button");
  button.type = "button";
  button.className = "instrument-reset";
  button.textContent = "Reset";
  button.addEventListener("click", () => restoreControls(fields));
  rail.append(button);
}
