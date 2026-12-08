/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Catalogue and pathway labels. The registries live in map.js. */

import { LABS, PATHWAYS } from "./map.js";

export function publicationLabel(publication) {
  if (publication === "available") return "Available now";
  if (publication === "partial") return "Partly open";
  if (publication === "planned") return "Planned";
  return "Unspecified";
}

export function publicationState(publication) {
  if (publication === "available") return "now";
  if (publication === "partial") return "partial";
  if (publication === "planned") return "planned";
  return "planned";
}

export function labCount(courseId) {
  return LABS.filter((lab) => lab.courseId === courseId).length;
}

export function pathwayOf(courseId) {
  return PATHWAYS.find((path) => (path.courses || []).includes(courseId)) || null;
}

export function matchesCatalogue(course, query, pathwayId) {
  const q = String(query || "").trim().toLowerCase();
  const text = `${course.title} ${course.lead || ""}`.toLowerCase();
  if (q && !text.includes(q)) return false;
  if (pathwayId && pathwayOf(course.id)?.id !== pathwayId) return false;
  return true;
}

export function catalogueCountLabel(shown) {
  return shown === 1 ? "1 course" : `${shown} courses`;
}

export function lessonCountLabel(count) {
  return count === 1 ? "1 lesson" : `${count} lessons`;
}

export function labCountLabel(count) {
  return count === 1 ? "1 laboratory" : `${count} laboratories`;
}
