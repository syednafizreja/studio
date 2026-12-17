/* MIT. Copyright 2026 Syed Nafiz Reja Hasib. */

const META = ["id", "title", "tags", "rubric", "objective", "method", "assumptions", "level"];

function meta(extra) {
  const more = extra && typeof extra === "object" ? extra : {};
  const copy = {};
  for (const key of META) {
    if (more[key] != null) copy[key] = more[key];
  }
  return { more, copy };
}

export function numeric(prompt, hint, step, because, expect, tolerance, digits, unit, rel = 0, extra = null) {
  const { more, copy } = meta(extra);
  return {
    kind: "numeric",
    prompt,
    hint,
    step,
    because,
    expect,
    tolerance,
    digits,
    unit,
    rel,
    near: more.near || "Keep the unknown in the equation. The final number stays hidden until you ask for the worked solution.",
    fault: typeof more.fault === "function" ? more.fault : null,
    ...copy,
  };
}

export function choice(prompt, hint, step, because, worked, correct, options, extra = null) {
  const { more, copy } = meta(extra);
  return {
    kind: "choice",
    prompt,
    hint,
    step,
    because,
    worked,
    correct,
    options,
    near: more.near || "Name the claim the question asks for. The accepted choice stays hidden until you ask for the worked solution.",
    ...copy,
  };
}

export function pair(lessonId, primary, follow) {
  return {
    lessonId,
    primary: { ...primary, id: `${lessonId}:primary`, level: "worked" },
    follow: { ...follow, id: `${lessonId}:follow`, level: "independent" },
  };
}

export function option(value, label, why) {
  return { value, label, why };
}
