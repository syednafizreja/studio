/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Personal learning record. Existing keys keep their names.
   IndexedDB mirrors them. A skip is not mastery and not a certificate. */

import { LEARN_KEY, LEGACY_COURSE_KEYS, STUDIO_KEY } from "./engine.js";

export const RECORD_KEY = "academy-record-v1";
export const CARD_CAPTION = "Personal learning record. Not a certificate.";
export const HASH_NOTE = "FNV-1a of this record. Not SHA-256.";

export function emptyRecord() {
  return { version: 1, name: "", skips: [], log: [], days: [], clears: [] };
}

function asList(value) {
  return Array.isArray(value) ? value.filter((item) => typeof item === "string" && item) : [];
}

export function normaliseRecord(raw) {
  const base = emptyRecord();
  if (!raw || typeof raw !== "object") return base;
  base.name = typeof raw.name === "string" ? raw.name.slice(0, 80) : "";
  base.skips = [...new Set(asList(raw.skips))];
  base.days = [...new Set(asList(raw.days))].sort();
  base.clears = [];
  const seen = new Set();
  for (const item of Array.isArray(raw.clears) ? raw.clears : []) {
    if (!item || typeof item.id !== "string" || seen.has(item.id)) continue;
    seen.add(item.id);
    base.clears.push({ id: item.id, at: Number.isFinite(item.at) ? item.at : 0 });
  }
  base.log = [];
  for (const item of Array.isArray(raw.log) ? raw.log : []) {
    if (!item || typeof item.id !== "string") continue;
    base.log.push({
      id: item.id,
      at: Number.isFinite(item.at) ? item.at : 0,
      ok: Boolean(item.ok),
      residual: Number.isFinite(item.residual) ? item.residual : null,
      tolerance: typeof item.tolerance === "string" ? item.tolerance : "",
    });
  }
  return base;
}

export function readRecord(storage) {
  try {
    return normaliseRecord(JSON.parse(storage.getItem(RECORD_KEY) || "null"));
  } catch {
    return emptyRecord();
  }
}

export function writeRecord(storage, record) {
  storage.setItem(RECORD_KEY, JSON.stringify(normaliseRecord(record)));
  return true;
}

export function fnv1a(text) {
  let hash = 0x811c9dc5;
  const bytes = new TextEncoder().encode(String(text));
  for (const byte of bytes) {
    hash ^= byte;
    hash = Math.imul(hash, 0x01000193);
  }
  return (hash >>> 0).toString(16).padStart(8, "0");
}

export function recordHash(record, studioIds) {
  const body = JSON.stringify({
    name: record?.name || "",
    skips: [...(record?.skips || [])].sort(),
    clears: [...(record?.clears || [])].map((item) => item.id).sort(),
    studio: [...(studioIds || [])].sort(),
  });
  return fnv1a(body);
}

export function cardModel({ name, date, title, hash }) {
  return {
    caption: CARD_CAPTION,
    hashNote: HASH_NOTE,
    name: name || "Learner",
    date: date || "",
    title: title || "",
    hash: hash || "",
  };
}

export function addSkip(record, ids) {
  const next = normaliseRecord(record);
  next.skips = [...new Set(next.skips.concat(asList(ids)))];
  return next;
}

export function masteryFromSkip() {
  return false;
}

export function dayKey(now) {
  const date = new Date(now);
  const month = String(date.getMonth() + 1).padStart(2, "0");
  const day = String(date.getDate()).padStart(2, "0");
  return `${date.getFullYear()}-${month}-${day}`;
}

function shiftDay(key, delta) {
  const [year, month, day] = key.split("-").map(Number);
  const date = new Date(year, month - 1, day);
  date.setDate(date.getDate() + delta);
  return dayKey(date.getTime());
}

export function noteDay(record, now) {
  const next = normaliseRecord(record);
  const key = dayKey(now);
  if (!next.days.includes(key)) next.days = next.days.concat(key).sort();
  return next;
}

export function noteClear(record, id, now) {
  const next = noteDay(record, now);
  if (!next.clears.some((item) => item.id === id)) next.clears.push({ id, at: now });
  return next;
}

export function noteCheck(record, entry) {
  const next = normaliseRecord(record);
  next.log = next.log.concat({
    id: entry.id,
    at: Number.isFinite(entry.at) ? entry.at : Date.now(),
    ok: Boolean(entry.ok),
    residual: Number.isFinite(entry.residual) ? entry.residual : null,
    tolerance: entry.tolerance || "",
  });
  return next;
}

export function streakCount(days, today) {
  const set = new Set(days || []);
  let cursor = today;
  if (!set.has(cursor)) {
    cursor = shiftDay(cursor, -1);
    if (!set.has(cursor)) return 0;
  }
  let count = 0;
  while (set.has(cursor)) {
    count += 1;
    cursor = shiftDay(cursor, -1);
  }
  return count;
}

export function clearsThisWeek(clears, now) {
  const start = now - 6 * 86_400_000;
  return (clears || []).filter((item) => item.at >= start && item.at <= now).length;
}

function courseKeys() {
  return Object.values(LEGACY_COURSE_KEYS);
}

export function exportBundle(storage) {
  const record = readRecord(storage);
  const courses = {};
  for (const key of courseKeys()) courses[key] = storage.getItem(key);
  return {
    version: 1,
    exportedAt: new Date().toISOString(),
    name: record.name,
    learn: storage.getItem(LEARN_KEY),
    studio: storage.getItem(STUDIO_KEY),
    courses,
    record,
    note: CARD_CAPTION,
  };
}

function writeIfString(storage, key, value) {
  if (typeof value === "string") storage.setItem(key, value);
}

export function importBundle(storage, payload) {
  if (!payload || payload.version !== 1) throw new Error("This file is not an Academy record.");
  writeIfString(storage, LEARN_KEY, payload.learn);
  writeIfString(storage, STUDIO_KEY, payload.studio);
  const courses = payload.courses || {};
  for (const key of courseKeys()) writeIfString(storage, key, courses[key]);
  const current = readRecord(storage);
  const incoming = normaliseRecord(payload.record);
  const clears = new Map(current.clears.map((item) => [item.id, item.at]));
  for (const item of incoming.clears) {
    if (!clears.has(item.id)) clears.set(item.id, item.at);
  }
  const merged = normaliseRecord({
    name: incoming.name || current.name,
    skips: current.skips.concat(incoming.skips),
    days: current.days.concat(incoming.days),
    clears: [...clears].map(([id, at]) => ({ id, at })),
    log: current.log.concat(incoming.log),
  });
  writeRecord(storage, merged);
  return merged;
}

export function rememberStudioClear(storage, clearedIds, roomId, now = Date.now()) {
  storage.setItem(STUDIO_KEY, JSON.stringify(clearedIds));
  let record = noteClear(readRecord(storage), roomId, now);
  writeRecord(storage, record);
  return record;
}

export function queueMirror(storage) {
  if (typeof indexedDB === "undefined") return Promise.resolve({ limited: true });
  return mirrorBundle(storage).catch(() => ({ limited: true }));
}

function openDb() {
  return new Promise((resolve, reject) => {
    const request = indexedDB.open("academy-record", 1);
    request.onerror = () => reject(request.error);
    request.onupgradeneeded = () => {
      if (!request.result.objectStoreNames.contains("mirror")) request.result.createObjectStore("mirror");
    };
    request.onsuccess = () => resolve(request.result);
  });
}

function idbGet(db) {
  return new Promise((resolve, reject) => {
    const tx = db.transaction("mirror", "readonly");
    const request = tx.objectStore("mirror").get("bundle");
    request.onerror = () => reject(request.error);
    request.onsuccess = () => resolve(request.result || null);
  });
}

function idbSet(db, bundle) {
  return new Promise((resolve, reject) => {
    const tx = db.transaction("mirror", "readwrite");
    tx.oncomplete = () => resolve(true);
    tx.onerror = () => reject(tx.error);
    tx.objectStore("mirror").put(bundle, "bundle");
  });
}

export async function hydrate(storage) {
  if (typeof indexedDB === "undefined") return { limited: true, record: readRecord(storage) };
  try {
    const db = await openDb();
    const mirrored = await idbGet(db);
    const localEmpty = !storage.getItem(STUDIO_KEY) && !storage.getItem(LEARN_KEY) && !storage.getItem(RECORD_KEY);
    if (localEmpty && mirrored) importBundle(storage, mirrored);
    await idbSet(db, exportBundle(storage));
    db.close();
    return { limited: false, record: readRecord(storage) };
  } catch {
    return { limited: true, record: readRecord(storage) };
  }
}

async function mirrorBundle(storage) {
  const db = await openDb();
  await idbSet(db, exportBundle(storage));
  db.close();
  return { limited: false };
}

export function downloadBundle(storage) {
  const payload = exportBundle(storage);
  const blob = new Blob([JSON.stringify(payload, null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "academy-record.json";
  link.click();
  URL.revokeObjectURL(url);
  return payload;
}

export function readStudioIds(storage) {
  try {
    const parsed = JSON.parse(storage.getItem(STUDIO_KEY) || "[]");
    return Array.isArray(parsed) ? parsed.filter((id) => typeof id === "string") : [];
  } catch {
    return [];
  }
}
