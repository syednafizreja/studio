/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

export function numeric(prompt, hint, step, because, expect, tolerance, digits, unit, rel = 0) {
  return { kind: "numeric", prompt, hint, step, because, expect, tolerance, digits, unit, rel };
}

export function choice(prompt, hint, step, because, worked, correct, options) {
  return { kind: "choice", prompt, hint, step, because, worked, correct, options };
}

export function pair(lessonId, primary, follow) {
  return { lessonId, primary, follow };
}

export function option(value, label, why) {
  return { value, label, why };
}
