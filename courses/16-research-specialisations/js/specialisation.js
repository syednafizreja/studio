/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Stored ShellBench marks already printed on the Academy homepage.
   This file does not recompute the count. */

export const LESSONS = [
  ["00", "00-specialisation.html", "What a specialisation is"],
  ["01", "01-seismic.html", "Seismic models, without a shake table"],
  ["02", "02-shells.html", "Shells, form-finding, and what was not analysed"],
  ["03", "03-materials.html", "The return map is not the fuse"],
  ["04", "04-optimisation.html", "A non-dominated set is not the global front"],
  ["05", "05-carbon.html", "The stored carbon count, with its boundary"],
  ["06", "06-pavement.html", "A pavement model is not a pavement that was built"],
  ["07", "07-next.html", "The next study, with the door still named"],
];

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
