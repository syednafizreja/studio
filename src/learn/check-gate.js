/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   A miss does not print the number the student is meant to find.
   A lesson is marked only after the numeric and choice checks on the page have passed. */

export const HIDDEN_MISS = "Not yet. Return to the equation on this page. The check does not give the number.";

export function missWithoutAnswer(form) {
  const custom = form?.dataset?.miss;
  return custom || HIDDEN_MISS;
}

export function checksPassed(root = globalThis.document) {
  if (!root?.querySelectorAll) return true;
  const forms = [...root.querySelectorAll("form[data-check='numeric'], form[data-check='choice']")];
  return forms.every((form) => form.querySelector(".check-result")?.dataset.state === "pass");
}

export function blockMark(node) {
  if (!node) return;
  node.textContent = "Pass the checks on this page before marking it.";
}
