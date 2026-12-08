/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Stored ShellBench marks already printed on the Academy homepage.
   This file does not recompute the count. */

export const WHOLE_BUILDING_FRACTION = 0.0566346;
export const FLOOR_FRACTION = 0.143377;
export const LIGHTER_BUILDINGS = 32;
export const BUILDINGS = 33;
export const NAMED_COURSES = 5;
export const SHAKE_TABLE_TESTS = 0;
export const FIELD_MEASUREMENTS = 0;

export function oneDecimalPercent(fraction) {
  return Math.round(fraction * 1000) / 10;
}

export function snapshot() {
  return {
    whole_percent: oneDecimalPercent(WHOLE_BUILDING_FRACTION),
    floor_percent: oneDecimalPercent(FLOOR_FRACTION),
    lighter_buildings: LIGHTER_BUILDINGS,
    buildings: BUILDINGS,
    named_courses: NAMED_COURSES,
    shake_table_tests: SHAKE_TABLE_TESTS,
    field_measurements: FIELD_MEASUREMENTS,
    hub_studies: 7,
  };
}

export function parseNumber(text) {
  const value = Number(String(text).trim());
  if (!Number.isFinite(value)) throw new Error("Enter a finite number.");
  return value;
}

export function formatNumber(value, digits) {
  return Number(value).toFixed(digits);
}
