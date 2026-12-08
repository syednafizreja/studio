/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Enhances the static catalogue. The list stays in the HTML if this file fails. */

import { COURSES } from "./map.js";
import { catalogueCountLabel, matchesCatalogue } from "./front.js";

function bootCatalogue() {
  document.body.dataset.surface = "editorial";
  const input = document.getElementById("course-search");
  const filter = document.getElementById("pathway-filter");
  const count = document.getElementById("catalogue-count");
  const empty = document.getElementById("catalogue-empty");
  const reset = document.getElementById("catalogue-reset");
  const active = document.getElementById("catalogue-active");
  const groups = [...document.querySelectorAll(".catalogue-group")];
  const rows = [...document.querySelectorAll("[data-course]")];
  if (!input || !filter || !count || !empty || !reset || !rows.length) return;
  const selects = ["subject-filter", "level-filter", "prereq-filter", "status-filter", "tool-filter"]
    .map((id) => document.getElementById(id))
    .filter(Boolean);

  const apply = () => {
    const query = input.value;
    const pathwayId = filter.value;
    const subject = valueOf("subject-filter");
    const level = valueOf("level-filter");
    const prereq = valueOf("prereq-filter");
    const status = valueOf("status-filter");
    const tool = valueOf("tool-filter");
    let shown = 0;
    for (const row of rows) {
      const course = COURSES.find((item) => item.id === row.dataset.course);
      let match = course ? matchesCatalogue(course, query, pathwayId) : false;
      if (subject && row.dataset.subject !== subject) match = false;
      if (level && row.dataset.level !== level) match = false;
      if (prereq && row.dataset.prereq !== prereq) match = false;
      if (status && row.dataset.publication !== status) match = false;
      if (tool && !(row.dataset.tools || "").split(" ").includes(tool)) match = false;
      row.hidden = !match;
      if (match) shown += 1;
    }
    for (const group of groups) {
      const any = [...group.querySelectorAll("[data-course]")].some((row) => !row.hidden);
      group.hidden = !any;
    }
    count.textContent = catalogueCountLabel(shown);
    empty.hidden = shown !== 0;
    if (active) {
      const labels = [query && `Search: ${query}`, pathwayId && `Pathway ${pathwayId}`, subject, level, prereq, status, tool]
        .filter(Boolean);
      active.textContent = labels.length ? `Filters: ${labels.join(". ")}.` : "No filters.";
    }
  };
  function valueOf(id) {
    const node = document.getElementById(id);
    return node ? node.value : "";
  }

  input.addEventListener("input", apply);
  filter.addEventListener("change", apply);
  for (const select of selects) select.addEventListener("change", apply);
  const form = document.getElementById("catalogue-form");
  if (form) {
    form.addEventListener("submit", (event) => {
      event.preventDefault();
      apply();
    });
  }
  reset.addEventListener("click", () => {
    input.value = "";
    filter.value = "";
    for (const select of selects) select.value = "";
    apply();
    input.focus();
  });
  apply();
}

if (typeof document !== "undefined") bootCatalogue();
