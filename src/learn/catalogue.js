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
  const groups = [...document.querySelectorAll(".catalogue-group")];
  const rows = [...document.querySelectorAll("[data-course]")];
  if (!input || !filter || !count || !empty || !reset || !rows.length) return;

  const apply = () => {
    const query = input.value;
    const pathwayId = filter.value;
    let shown = 0;
    for (const row of rows) {
      const course = COURSES.find((item) => item.id === row.dataset.course);
      const match = course ? matchesCatalogue(course, query, pathwayId) : false;
      row.hidden = !match;
      if (match) shown += 1;
    }
    for (const group of groups) {
      const any = [...group.querySelectorAll("[data-course]")].some((row) => !row.hidden);
      group.hidden = !any;
    }
    count.textContent = catalogueCountLabel(shown);
    empty.hidden = shown !== 0;
  };

  input.addEventListener("input", apply);
  filter.addEventListener("change", apply);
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
    apply();
    input.focus();
  });
  apply();
}

if (typeof document !== "undefined") bootCatalogue();
