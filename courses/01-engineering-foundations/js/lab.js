/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   The drawing reads systemReport. It does not keep a second set of numbers. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import {
  DRAW_AXIS,
  RESIDUAL_TOL_KN,
  componentMeaning,
  components2d,
  components3d,
  direction2d,
  direction3d,
  drawLength,
  equilibriumMeaning,
  formatForce,
  magnitude,
  parseForce,
  systemReport,
  workedJoint,
} from "./foundations.js";

const COLOURS = [0x22d3ee, 0xecebe8, 0x9aa3ab];
const INK = "#ecebe8";
const MUTED = "#9aa3ab";
const SAND = "#c6b59a";
const CYAN = "#22d3ee";

const state = {
  mode: "2d",
  webgl: null,
  checked: false,
  vectors: [],
};

let view = null;

function included() {
  return state.vectors.filter((vector) => vector.on !== false);
}

function report() {
  return systemReport(included());
}

function setNote(text, miss) {
  const note = document.querySelector("#gl-note");
  note.hidden = !text;
  note.dataset.state = miss ? "miss" : "";
  note.textContent = text || "";
}

function presetOne() {
  const parts = components2d(10, 30);
  return [{ name: "Vector 1", ...parts, thetaHint: 30 }];
}

function presetAdd() {
  return [
    { name: "Vector 1", ...components2d(10, 30), thetaHint: 30 },
    { name: "Vector 2", ...components2d(6, 150), thetaHint: 150 },
  ];
}

function presetJoint() {
  const joint = workedJoint();
  return [
    { name: "Cable A", ...joint.forceA, thetaHint: joint.thetaADeg },
    { name: "Cable B", ...joint.forceB, thetaHint: joint.thetaBDeg },
    { name: "Load", ...joint.load, thetaHint: -90 },
  ];
}

function loadPreset(kind) {
  const presets = { one: presetOne, add: presetAdd, joint: presetJoint };
  state.vectors = (presets[kind] || presetOne)();
  state.checked = kind === "joint";
  setNote("");
  renderForm();
  draw();
}

function addVector() {
  if (state.vectors.length >= 3) return;
  const parts = components2d(5, 0);
  state.vectors.push({ name: `Vector ${state.vectors.length + 1}`, ...parts, thetaHint: 0 });
  state.checked = false;
  renderForm();
  draw();
}

function removeVector(index) {
  state.vectors.splice(index, 1);
  state.checked = false;
  renderForm();
  draw();
}

function display(vector, key) {
  if (key === "name") return vector.name;
  if (key === "magnitude") return formatForce(magnitude(vector), 3);
  if (key === "x" || key === "y" || key === "z") return formatForce(vector[key], 3);
  if (key === "theta") {
    const angle = direction2d(vector);
    return formatForce(angle === null ? vector.thetaHint ?? 0 : angle, 1);
  }
  const direction = direction3d(vector);
  if (key === "azimuth") {
    const angle = direction.azimuthDeg === null ? vector.azimuthHint ?? 0 : direction.azimuthDeg;
    return formatForce(angle, 1);
  }
  const elevation = direction.elevationDeg === null ? vector.elevationHint ?? 0 : direction.elevationDeg;
  return formatForce(elevation, 1);
}

function syncInputs(skip) {
  document.querySelectorAll("#vectors [data-key]").forEach((input) => {
    if (input === skip) return;
    const vector = state.vectors[Number(input.dataset.index)];
    if (!vector) return;
    const next = display(vector, input.dataset.key);
    if (input.value !== next) input.value = next;
  });
}

function applyKey(vector, key, raw) {
  if (key === "name") {
    vector.name = raw.slice(0, 40);
    return;
  }
  const value = parseForce(raw);
  if (key === "magnitude") {
    if (state.mode === "2d") {
      const angle = direction2d(vector);
      const theta = angle === null ? vector.thetaHint ?? 0 : angle;
      const next = components2d(value, theta);
      vector.x = next.x;
      vector.y = next.y;
      vector.z = 0;
      vector.thetaHint = theta;
    } else {
      const direction = direction3d(vector);
      const azimuth = direction.azimuthDeg === null ? vector.azimuthHint ?? 0 : direction.azimuthDeg;
      const elevation = direction.elevationDeg === null ? vector.elevationHint ?? 0 : direction.elevationDeg;
      const next = components3d(value, azimuth, elevation);
      vector.x = next.x;
      vector.y = next.y;
      vector.z = next.z;
      vector.azimuthHint = azimuth;
      vector.elevationHint = elevation;
    }
    return;
  }
  if (key === "theta") {
    const next = components2d(magnitude(vector), value);
    vector.x = next.x;
    vector.y = next.y;
    vector.z = 0;
    vector.thetaHint = value;
    return;
  }
  if (key === "azimuth" || key === "elevation") {
    const direction = direction3d(vector);
    const azimuth = key === "azimuth" ? value : direction.azimuthDeg ?? vector.azimuthHint ?? 0;
    const elevation = key === "elevation" ? value : direction.elevationDeg ?? vector.elevationHint ?? 0;
    const next = components3d(magnitude(vector), azimuth, elevation);
    vector.x = next.x;
    vector.y = next.y;
    vector.z = next.z;
    vector.azimuthHint = azimuth;
    vector.elevationHint = elevation;
    return;
  }
  vector[key] = value;
  if (state.mode === "2d") vector.z = 0;
  const angle = direction2d(vector);
  if (angle !== null) vector.thetaHint = angle;
  const solid = direction3d(vector);
  if (solid.azimuthDeg !== null) vector.azimuthHint = solid.azimuthDeg;
  if (solid.elevationDeg !== null) vector.elevationHint = solid.elevationDeg;
}

function onInput(event) {
  const input = event.target;
  if (!input.dataset || !input.dataset.key) return;
  const vector = state.vectors[Number(input.dataset.index)];
  const error = document.querySelector("#entry-error");
  try {
    applyKey(vector, input.dataset.key, input.value);
    input.removeAttribute("aria-invalid");
    error.textContent = "";
    state.checked = false;
    syncInputs(input);
    draw();
  } catch (err) {
    input.setAttribute("aria-invalid", "true");
    error.textContent = err.message;
  }
}

function field(index, key, label, type) {
  const wrap = document.createElement("label");
  wrap.textContent = label;
  const input = document.createElement("input");
  input.dataset.index = String(index);
  input.dataset.key = key;
  input.value = display(state.vectors[index], key);
  if (type === "range") {
    input.type = "range";
    input.min = key === "magnitude" ? "0" : "-180";
    input.max = key === "magnitude" ? "20" : "180";
    input.step = key === "magnitude" ? "0.1" : "1";
    const shown = Number(input.value);
    if (Number.isFinite(shown)) input.value = String(Math.min(Number(input.max), Math.max(Number(input.min), shown)));
  } else {
    input.type = "text";
    input.inputMode = key === "name" ? "text" : "decimal";
    input.autocomplete = "off";
  }
  wrap.append(input);
  return wrap;
}

function renderForm() {
  const form = document.querySelector("#vectors");
  form.replaceChildren();
  state.vectors.forEach((vector, index) => {
    const box = document.createElement("fieldset");
    const legend = document.createElement("legend");
    legend.textContent = `Force ${index + 1}`;
    box.append(legend);
    const grid = document.createElement("div");
    grid.className = "vector-fields";
    grid.append(field(index, "name", "Name", "text"));
    grid.append(field(index, "magnitude", "Magnitude slider, 0 to 20 kN", "range"));
    grid.append(field(index, "magnitude", "Magnitude, kN", "text"));
    if (state.mode === "2d") {
      grid.append(field(index, "theta", "Angle slider, degrees from +x", "range"));
      grid.append(field(index, "theta", "Angle from +x, degrees", "text"));
    } else {
      grid.append(field(index, "azimuth", "Azimuth slider, degrees", "range"));
      grid.append(field(index, "azimuth", "Azimuth from +x toward +z, degrees", "text"));
      grid.append(field(index, "elevation", "Elevation slider, degrees", "range"));
      grid.append(field(index, "elevation", "Elevation toward +y, degrees", "text"));
    }
    grid.append(field(index, "x", "X component, kN", "text"));
    grid.append(field(index, "y", "Y component, kN", "text"));
    const z = field(index, "z", "Z component, kN", "text");
    if (state.mode === "2d") z.querySelector("input").disabled = true;
    grid.append(z);
    box.append(grid);
    const remove = document.createElement("button");
    remove.type = "button";
    remove.textContent = `Remove force ${index + 1}`;
    remove.addEventListener("click", () => removeVector(index));
    box.append(remove);
    form.append(box);
  });
  const add = document.querySelector("#add-vector");
  add.disabled = state.vectors.length >= 3;
}

function flattenZ() {
  const dropped = state.vectors.some((vector) => Math.abs(vector.z) >= RESIDUAL_TOL_KN);
  state.vectors.forEach((vector) => {
    vector.z = 0;
  });
  if (dropped) {
    setNote("The plane view sets each Z component to 0. A part that pointed toward you or away from you is no longer in the force.", true);
  }
}

async function showMode(mode) {
  state.mode = mode;
  const solidWanted = mode === "3d";
  if (solidWanted && state.webgl === null) await ensureGL();
  const solid = solidWanted && state.webgl === true;
  document.querySelector("#view-2d").hidden = solid;
  document.querySelector("#view-3d").hidden = !solid;
  document.querySelector("#mode-2d").setAttribute("aria-pressed", String(!solid));
  document.querySelector("#mode-3d").setAttribute("aria-pressed", String(solid));
  if (mode === "2d") flattenZ();
  if (solidWanted && state.webgl === false) {
    setNote("This browser did not start the solid view. The plane drawing uses the same forces and the same calculation.", true);
  }
  renderForm();
  if (solid && view) sizeGL();
  draw();
}

function meaningText(current) {
  const lines = [];
  if (current.vectors.length === 0) {
    lines.push("No force is included. The residual is zero because the list is empty, not because cables are holding a load.");
    return lines;
  }
  current.vectors.forEach((item) => {
    lines.push(`${item.name} has magnitude ${formatForce(item.magnitude)} kN.`);
    lines.push(componentMeaning(item.components.x, "x"));
    lines.push(componentMeaning(item.components.y, "y"));
    if (state.mode === "3d") lines.push(componentMeaning(item.components.z, "z"));
  });
  lines.push(`The resultant magnitude is ${formatForce(current.resultantMagnitude)} kN. The resultant is the vector sum. On a particle, one force equal to the resultant would replace the whole set.`);
  if (state.checked) lines.push(equilibriumMeaning(current.residualMagnitude));
  else lines.push("Press Check equilibrium to read the residual as a balance check. The resultant above is already that unbalanced force.");
  const clipped = current.vectors.some((item) => drawLength(item.magnitude).clippedForDrawing);
  if (clipped) lines.push("An arrow longer than the axes is clipped in the drawing. The number in this panel is not clipped.");
  return lines;
}

function fillNumbers() {
  const current = report();
  const root = document.querySelector("#numbers");
  root.replaceChildren();
  const list = document.createElement("dl");
  current.vectors.forEach((item) => {
    addRow(list, `${item.name} magnitude`, `${formatForce(item.magnitude)} kN`);
    addRow(list, `${item.name} X`, `${formatForce(item.components.x)} kN`);
    addRow(list, `${item.name} Y`, `${formatForce(item.components.y)} kN`);
    addRow(list, `${item.name} Z`, `${formatForce(item.components.z)} kN`);
  });
  addRow(list, "Resultant X", `${formatForce(current.resultant.x)} kN`);
  addRow(list, "Resultant Y", `${formatForce(current.resultant.y)} kN`);
  addRow(list, "Resultant Z", `${formatForce(current.resultant.z)} kN`);
  addRow(list, "Resultant magnitude", `${formatForce(current.resultantMagnitude)} kN`);
  addRow(list, "Residual X", `${formatForce(current.residual.x)} kN`);
  addRow(list, "Residual Y", `${formatForce(current.residual.y)} kN`);
  addRow(list, "Residual Z", `${formatForce(current.residual.z)} kN`);
  root.append(list);
  const meaning = document.querySelector("#meaning");
  meaning.replaceChildren();
  meaningText(current).forEach((line) => {
    const paragraph = document.createElement("p");
    paragraph.textContent = line;
    meaning.append(paragraph);
  });
  drawPlane(current);
  if (view && state.mode === "3d" && state.webgl === true) drawSolid(current);
}

function addRow(list, name, value) {
  const term = document.createElement("dt");
  term.textContent = name;
  const data = document.createElement("dd");
  data.textContent = value;
  list.append(term, data);
}

function draw() {
  fillNumbers();
}

function arrowPoints(x, y, scale, cx, cy) {
  return [cx + x * scale, cy - y * scale];
}

function drawPlane(current) {
  const host = document.querySelector("#view-2d");
  const svgNS = "http://www.w3.org/2000/svg";
  const width = 640;
  const height = 480;
  const cx = 300;
  const cy = 250;
  const reach = [1];
  current.vectors.forEach((item) => {
    reach.push(Math.abs(item.components.x), Math.abs(item.components.y));
  });
  reach.push(Math.abs(current.resultant.x), Math.abs(current.resultant.y));
  const scale = Math.min(22, 190 / Math.max(...reach));
  const svg = document.createElementNS(svgNS, "svg");
  svg.setAttribute("viewBox", `0 0 ${width} ${height}`);
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", "Plane drawing of the forces on one point. X points right and Y points up. The numbers are in the panel.");
  const axis = (x1, y1, x2, y2) => {
    const line = document.createElementNS(svgNS, "line");
    line.setAttribute("x1", x1);
    line.setAttribute("y1", y1);
    line.setAttribute("x2", x2);
    line.setAttribute("y2", y2);
    line.setAttribute("stroke", MUTED);
    line.setAttribute("stroke-width", "1.5");
    svg.append(line);
  };
  axis(70, cy, 560, cy);
  axis(cx, 430, cx, 50);
  const label = (text, x, y) => {
    const node = document.createElementNS(svgNS, "text");
    node.setAttribute("x", x);
    node.setAttribute("y", y);
    node.setAttribute("fill", INK);
    node.setAttribute("font-size", "16");
    node.setAttribute("font-family", "Geist, sans-serif");
    node.textContent = text;
    svg.append(node);
  };
  label("X, kN", 500, cy - 10);
  label("Y, kN", cx + 8, 42);
  label("+", 548, cy + 18);
  label("+", cx - 16, 58);
  const colours = [CYAN, INK, MUTED];
  current.vectors.forEach((item, index) => {
    const [x2, y2] = arrowPoints(item.components.x, item.components.y, scale, cx, cy);
    paintArrow(svg, cx, cy, x2, y2, colours[index] || INK);
  });
  const resultantColour = state.checked && current.residualMagnitude >= RESIDUAL_TOL_KN ? SAND : INK;
  const [rx, ry] = arrowPoints(current.resultant.x, current.resultant.y, scale, cx, cy);
  paintArrow(svg, cx, cy, rx, ry, resultantColour, true);
  host.replaceChildren(svg);
}

function paintArrow(svg, x1, y1, x2, y2, colour, dashed) {
  const svgNS = "http://www.w3.org/2000/svg";
  const line = document.createElementNS(svgNS, "line");
  line.setAttribute("x1", x1);
  line.setAttribute("y1", y1);
  line.setAttribute("x2", x2);
  line.setAttribute("y2", y2);
  line.setAttribute("stroke", colour);
  line.setAttribute("stroke-width", dashed ? "3" : "2");
  if (dashed) line.setAttribute("stroke-dasharray", "7 5");
  svg.append(line);
  const dx = x2 - x1;
  const dy = y2 - y1;
  const length = Math.hypot(dx, dy);
  if (length < 8) return;
  const ux = dx / length;
  const uy = dy / length;
  const head = 12;
  const px = x2 - ux * head;
  const py = y2 - uy * head;
  const wing = document.createElementNS(svgNS, "path");
  wing.setAttribute(
    "d",
    `M ${x2} ${y2} L ${px - uy * 6} ${py + ux * 6} L ${px + uy * 6} ${py - ux * 6} Z`,
  );
  wing.setAttribute("fill", colour);
  svg.append(wing);
}

function makeLabel(THREE, text) {
  const canvas = document.createElement("canvas");
  canvas.width = 128;
  canvas.height = 64;
  const context = canvas.getContext("2d");
  context.fillStyle = INK;
  context.font = "32px sans-serif";
  context.textAlign = "center";
  context.textBaseline = "middle";
  context.fillText(text, 64, 32);
  const texture = new THREE.CanvasTexture(canvas);
  const material = new THREE.SpriteMaterial({ map: texture, transparent: true });
  const sprite = new THREE.Sprite(material);
  sprite.scale.set(0.9, 0.45, 1);
  return sprite;
}

async function ensureGL() {
  if (view || state.webgl === false) return;
  const canvas = document.querySelector("#gl");
  try {
    const THREE = await import("three");
    const { OrbitControls } = await import("three/addons/controls/OrbitControls.js");
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
    if (!renderer.getContext()) throw new Error("no context");
    renderer.setClearColor(0x09090a, 1);
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera(40, 1, 0.1, 100);
    camera.position.set(7, 5, 9);
    const controls = new OrbitControls(camera, canvas);
    controls.enableDamping = false;
    controls.enablePan = false;
    controls.target.set(0, 0, 0);
    controls.update();
    const forces = new THREE.Group();
    scene.add(forces);
    const axes = new THREE.Group();
    axes.add(new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), DRAW_AXIS, 0x6b6a66, 0.25, 0.12));
    axes.add(new THREE.ArrowHelper(new THREE.Vector3(0, 1, 0), new THREE.Vector3(), DRAW_AXIS, 0x6b6a66, 0.25, 0.12));
    axes.add(new THREE.ArrowHelper(new THREE.Vector3(0, 0, 1), new THREE.Vector3(), DRAW_AXIS, 0x6b6a66, 0.25, 0.12));
    const xLabel = makeLabel(THREE, "X");
    xLabel.position.set(DRAW_AXIS + 0.4, 0, 0);
    const yLabel = makeLabel(THREE, "Y");
    yLabel.position.set(0, DRAW_AXIS + 0.4, 0);
    const zLabel = makeLabel(THREE, "Z");
    zLabel.position.set(0, 0, DRAW_AXIS + 0.4);
    axes.add(xLabel, yLabel, zLabel);
    scene.add(axes);
    view = { THREE, renderer, scene, camera, controls, forces };
    controls.addEventListener("change", () => view.renderer.render(scene, camera));
    canvas.addEventListener("webglcontextlost", (event) => {
      event.preventDefault();
      state.webgl = false;
      view = null;
      showMode("2d");
    });
    state.webgl = true;
  } catch {
    state.webgl = false;
    view = null;
  }
}

function sizeGL() {
  if (!view) return;
  const canvas = document.querySelector("#gl");
  const width = canvas.clientWidth || 640;
  const height = canvas.clientHeight || 384;
  view.renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  view.renderer.setSize(width, height, false);
  view.camera.aspect = width / height;
  view.camera.updateProjectionMatrix();
  view.renderer.render(view.scene, view.camera);
}

function drawSolid(current) {
  while (view.forces.children.length) {
    const child = view.forces.children[0];
    view.forces.remove(child);
    if (child.line && child.line.material) child.line.material.dispose();
    if (child.cone && child.cone.material) child.cone.material.dispose();
  }
  const colours = COLOURS;
  current.vectors.forEach((item, index) => addSolidArrow(item.components, colours[index] || 0xecebe8, false));
  const colour = state.checked && current.residualMagnitude >= RESIDUAL_TOL_KN ? 0xc6b59a : 0xecebe8;
  addSolidArrow(current.resultant, colour, true);
  view.renderer.render(view.scene, view.camera);
}

function addSolidArrow(components, colour, wide) {
  const length = magnitude(components);
  if (length < 1e-8) return;
  const drawn = drawLength(length);
  const direction = new view.THREE.Vector3(components.x, components.y, components.z).normalize();
  const head = wide ? 0.35 : 0.28;
  view.forces.add(new view.THREE.ArrowHelper(direction, new view.THREE.Vector3(), drawn.clipped, colour, head, wide ? 0.16 : 0.1));
}

function orbitBy(dTheta, dPhi) {
  if (!view) return;
  const offset = view.camera.position.clone().sub(view.controls.target);
  const spherical = new view.THREE.Spherical().setFromVector3(offset);
  spherical.theta += dTheta;
  spherical.phi = Math.max(0.15, Math.min(Math.PI - 0.15, spherical.phi + dPhi));
  offset.setFromSpherical(spherical);
  view.camera.position.copy(view.controls.target).add(offset);
  view.camera.lookAt(view.controls.target);
  view.controls.update();
  view.renderer.render(view.scene, view.camera);
}

function boot() {
  const hash = location.hash.replace("#", "");
  loadPreset(hash === "add" || hash === "joint" ? hash : "one");
  document.querySelector("#vectors").addEventListener("input", onInput);
  document.querySelector("#add-vector").addEventListener("click", addVector);
  document.querySelector("#mode-2d").addEventListener("click", () => showMode("2d"));
  document.querySelector("#mode-3d").addEventListener("click", () => showMode("3d"));
  document.querySelector("#preset-one").addEventListener("click", () => loadPreset("one"));
  document.querySelector("#preset-add").addEventListener("click", () => loadPreset("add"));
  document.querySelector("#preset-joint").addEventListener("click", () => loadPreset("joint"));
  document.querySelector("#check-balance").addEventListener("click", () => {
    state.checked = true;
    draw();
  });
  document.querySelector("#turn-left").addEventListener("click", () => orbitBy(-0.25, 0));
  document.querySelector("#turn-right").addEventListener("click", () => orbitBy(0.25, 0));
  document.querySelector("#turn-up").addEventListener("click", () => orbitBy(0, -0.15));
  document.querySelector("#turn-down").addEventListener("click", () => orbitBy(0, 0.15));
  document.querySelector("#reset-view").addEventListener("click", () => {
    if (!view) return;
    view.camera.position.set(7, 5, 9);
    view.controls.target.set(0, 0, 0);
    view.controls.update();
    view.renderer.render(view.scene, view.camera);
  });
  window.addEventListener("resize", () => {
    if (state.mode === "3d") sizeGL();
  });
}

boot();

if (typeof document !== "undefined") mountLaboratory(document);
