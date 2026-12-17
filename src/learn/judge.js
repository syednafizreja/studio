/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Numerical checks use the caller's calculated value and an explicit tolerance. */

const NUMBER_TEXT = /^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?$/;

export function parseAnswer(text) {
  if (typeof text !== "string") return { ok: false, message: "Enter the digits of the number." };
  const trimmed = text.trim();
  if (!NUMBER_TEXT.test(trimmed)) return { ok: false, message: "Enter a finite number, such as 12.5 or 0.02." };
  const value = Number(trimmed);
  if (!Number.isFinite(value)) return { ok: false, message: "Enter a finite number." };
  return { ok: true, value };
}

export function formatShow(value, digits = 4) {
  if (!Number.isFinite(value)) return "not a finite number";
  const fixed = value.toFixed(digits);
  if (value !== 0 && Number(fixed) === 0) return value.toExponential(2);
  return fixed;
}

export function acceptanceLimit(expected, tolerance, rel = 0) {
  return tolerance + rel * Math.abs(expected);
}

function factorOff(got, expected, tolerance) {
  if (expected === 0 || got === 0) return false;
  const scale = Math.max(tolerance, 1e-9 * Math.abs(expected));
  return Math.abs(got * 1000 - expected) <= scale * 1000 || Math.abs(got - expected * 1000) <= scale * 1000;
}

export function judgeNumeric(text, expected, tolerance, rel = 0) {
  const parsed = parseAnswer(text);
  if (!parsed.ok) return { verdict: "invalid", message: parsed.message };
  const limit = acceptanceLimit(expected, tolerance, rel);
  const diff = Math.abs(parsed.value - expected);
  if (diff <= limit) return { verdict: "correct", message: "The value matches the calculation." };
  if (expected !== 0 && Math.abs(Math.abs(parsed.value) - Math.abs(expected)) <= limit && parsed.value * expected < 0) {
    return {
      verdict: "partial",
      message: "Partly correct. The magnitude matches the calculation. The sign does not, so the direction is reversed.",
    };
  }
  if (factorOff(parsed.value, expected, tolerance)) {
    return {
      verdict: "partial",
      message: "Partly correct. The digits sit a factor of 1000 away from the calculation. That factor is a change of unit.",
    };
  }
  return {
    verdict: "incorrect",
    message: `Incorrect. The absolute difference is outside the tolerance of ${formatShow(limit, 6)}.`,
  };
}

export function judgeChoice(value, problem) {
  if (!value) return { verdict: "invalid", message: "Choose one answer before the check." };
  if (value === problem.correct) return { verdict: "correct", message: `Correct. ${problem.because}` };
  const selected = problem.options.find((option) => option.value === value);
  const why = selected ? selected.why : "That option is not accepted by this check.";
  return { verdict: "incorrect", message: `Incorrect. ${why}` };
}

export function judgeSide(side, answer) {
  if (side.kind === "choice") return judgeChoice(answer, side);
  const judged = judgeNumeric(answer, side.expect(), side.tolerance, side.rel || 0);
  if (judged.verdict !== "incorrect" || typeof side.fault !== "function") return judged;
  const parsed = parseAnswer(answer);
  if (!parsed.ok) return judged;
  const note = side.fault(parsed.value);
  if (!note) return judged;
  const hidden = formatShow(side.expect(), side.digits ?? 4);
  if (String(note).includes(hidden)) return judged;
  return { ...judged, message: note };
}

export function sideOf(item, stage) {
  if (stage === "follow") return item.follow;
  return item.primary;
}

export function workedSentence(side) {
  if (side.kind === "choice") return side.worked;
  const value = side.expect();
  const unit = side.unit ? ` ${side.unit}` : "";
  return `${side.because} The calculation gives ${formatShow(value, side.digits ?? 4)}${unit}.`;
}

export function toleranceSentence(side) {
  if (side.kind !== "numeric") return "One choice, then a second case.";
  const rel = side.rel ? ` plus ${side.rel} times the magnitude` : "";
  return `Absolute tolerance ${formatShow(side.tolerance, 6)}${rel}.`;
}
