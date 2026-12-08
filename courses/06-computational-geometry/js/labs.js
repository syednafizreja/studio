/* MIT. Copyright 2026 Syed Nafiz Reja Hasib.
   Browser pictures for Course 06. These functions are JavaScript.
   They do not run Python. A surface drawn here is not a form-found shell. */

import { mountLaboratory } from "../../../src/learn/laboratory.js";

import * as geo from "./geometry.js";

const NS = "http://www.w3.org/2000/svg";
const INK = "#ecebe8";
const CYAN = "#22d3ee";
const SAND = "#c6b59a";
const GREY = "#9aa3ab";

function say(value) {
  const node = document.querySelector("#readout");
  if (node) node.textContent = value;
}

function svgRoot() {
  const svg = document.querySelector("#plot");
  if (!svg) return null;
  while (svg.firstChild) svg.removeChild(svg.firstChild);
  return svg;
}

function el(name, attrs) {
  const node = document.createElementNS(NS, name);
  for (const [key, value] of Object.entries(attrs)) node.setAttribute(key, String(value));
  return node;
}

function text(svg, x, y, value, fill = INK, size = 14) {
  const node = el("text", { x, y, fill, "font-size": size, "font-family": "Geist, ui-monospace, sans-serif" });
  node.textContent = value;
  svg.append(node);
}

function line(svg, x1, y1, x2, y2, stroke = INK, width = 2) {
  svg.append(el("line", { x1, y1, x2, y2, stroke, "stroke-width": width, "stroke-linecap": "round" }));
}

function field(form, name, label, value, step = "0.1") {
  const wrap = document.createElement("label");
  wrap.append(document.createTextNode(label));
  const input = document.createElement("input");
  input.name = name;
  input.type = "number";
  input.step = step;
  input.value = String(value);
  wrap.append(input);
  form.append(wrap);
  return input;
}

function formOf() {
  const form = document.querySelector("#controls");
  form.textContent = "";
  return form;
}

function watch(form, draw) {
  form.addEventListener("input", () => {
    try {
      draw();
    } catch (error) {
      say(error.message);
    }
  });
  draw();
}

function numberValue(form, name) {
  return geo.parseNumber(form.querySelector(`[name='${name}']`).value);
}

function dragStrip(caption, onFraction) {
  const strip = document.createElement("div");
  strip.className = "drag-strip";
  strip.tabIndex = 0;
  const label = document.createElement("span");
  label.textContent = caption;
  strip.append(label);
  const apply = (clientX) => {
    const rect = strip.getBoundingClientRect();
    const fraction = Math.min(1, Math.max(0, (clientX - rect.left) / rect.width));
    onFraction(fraction);
  };
  strip.addEventListener("pointerdown", (event) => {
    strip.setPointerCapture(event.pointerId);
    apply(event.clientX);
  });
  strip.addEventListener("pointermove", (event) => {
    if (strip.hasPointerCapture(event.pointerId)) apply(event.clientX);
  });
  return strip;
}

function mapRange(fraction, start, end) {
  return start + fraction * (end - start);
}

function clearScene(scene) {
  for (const child of [...scene.children]) {
    scene.remove(child);
    if (child.geometry) child.geometry.dispose();
    if (child.material) child.material.dispose();
  }
}

async function mountSolid(draw) {
  const canvas = document.querySelector("#gl");
  if (!canvas) return null;
  let THREE;
  try {
    THREE = await import("three");
  } catch (error) {
    canvas.hidden = true;
    return null;
  }
  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
  } catch (error) {
    canvas.hidden = true;
    return null;
  }
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x09090a);
  const camera = new THREE.PerspectiveCamera(40, 640 / 384, 0.05, 80);
  const pose = { yaw: 0.8, pitch: 0.4, drag: null };
  const render = () => {
    const width = canvas.clientWidth || 640;
    const height = canvas.clientHeight || 384;
    renderer.setSize(width, height, false);
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    clearScene(scene);
    addAxes(THREE, scene);
    draw(THREE, scene);
    const radius = 16;
    camera.position.set(
      radius * Math.cos(pose.pitch) * Math.sin(pose.yaw),
      radius * Math.sin(pose.pitch) + 1,
      radius * Math.cos(pose.pitch) * Math.cos(pose.yaw),
    );
    camera.lookAt(0, 1, 0);
    renderer.render(scene, camera);
  };
  canvas.addEventListener("pointerdown", (event) => {
    pose.drag = { x: event.clientX, y: event.clientY, yaw: pose.yaw, pitch: pose.pitch };
    canvas.setPointerCapture(event.pointerId);
  });
  canvas.addEventListener("pointermove", (event) => {
    if (!pose.drag) return;
    pose.yaw = pose.drag.yaw + (event.clientX - pose.drag.x) * 0.008;
    pose.pitch = Math.max(-0.6, Math.min(1.2, pose.drag.pitch + (pose.drag.y - event.clientY) * 0.008));
    render();
  });
  canvas.addEventListener("pointerup", () => {
    pose.drag = null;
  });
  const reset = document.createElement("button");
  reset.type = "button";
  reset.id = "reset-view";
  reset.textContent = "Reset view";
  canvas.insertAdjacentElement("afterend", reset);
  reset.addEventListener("click", () => {
    pose.yaw = 0.8;
    pose.pitch = 0.4;
    render();
  });
  return { render };
}

function addAxes(THREE, scene) {
  segment(THREE, scene, [0, 0, 0], [4, 0, 0], CYAN);
  segment(THREE, scene, [0, 0, 0], [0, 4, 0], INK);
  segment(THREE, scene, [0, 0, 0], [0, 0, 4], SAND);
}

function segment(THREE, scene, start, end, color) {
  const geometry = new THREE.BufferGeometry().setFromPoints([
    new THREE.Vector3(...start),
    new THREE.Vector3(...end),
  ]);
  scene.add(new THREE.Line(geometry, new THREE.LineBasicMaterial({ color })));
}

function polyline(THREE, scene, points, color) {
  const geometry = new THREE.BufferGeometry().setFromPoints(points.map((point) => new THREE.Vector3(...point)));
  scene.add(new THREE.Line(geometry, new THREE.LineBasicMaterial({ color })));
}

function labCoordinates() {
  const form = formOf();
  field(form, "x", "Node B, x (m)", 6, "0.1");
  field(form, "y", "Node B, y upward (m)", 4, "0.1");
  field(form, "z", "Node B, z toward you (m)", 0, "0.1");
  const strip = dragStrip("Drag to move B in the x-y plane. The number fields stay in charge of z.", (fraction) => {
    form.querySelector("[name='x']").value = geo.formatNumber(mapRange(fraction, 0, 8), 2);
    form.querySelector("[name='y']").value = geo.formatNumber(mapRange(1 - fraction, 0, 6), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  let solid = null;
  const draw = () => {
    const end = [numberValue(form, "x"), numberValue(form, "y"), numberValue(form, "z")];
    const length = geo.distance(geo.NODE_A, end);
    const offset = geo.sub(end, geo.NODE_A);
    let directionLine = "Unit direction is undefined. Node B is at node A, so the vector has no direction.";
    if (length !== 0) {
      const direction = geo.unit(offset);
      directionLine = `Unit direction = (${geo.formatNumber(direction[0], 4)}, ${geo.formatNumber(direction[1], 4)}, ${geo.formatNumber(direction[2], 4)}).`;
    }
    const svg = svgRoot();
    if (svg) {
      const place = (point) => [80 + point[0] * 50, 220 - point[1] * 40];
      line(svg, 40, 220, 520, 220, GREY, 1);
      line(svg, 80, 260, 80, 30, GREY, 1);
      const endPoint = place(end);
      line(svg, 80, 220, endPoint[0], endPoint[1], CYAN, 3);
      text(svg, 16, 24, "x to the right, y upward. z is in the readout. This drawing does not need WebGL.", INK, 14);
    }
    say([
      `Distance AB = ${geo.formatNumber(length, 4)} m.`,
      directionLine,
      "Cyan is +x, ink is +y (up), sand is +z. Node A is the origin.",
      "The length is a geometric fact. It is not a member force.",
    ].join("\n"));
    if (solid) solid.render();
  };
  watch(form, draw);
  mountSolid((THREE, scene) => {
    const end = [numberValue(form, "x"), numberValue(form, "y"), numberValue(form, "z")];
    segment(THREE, scene, geo.NODE_A, end, CYAN);
  }).then((view) => {
    solid = view;
    if (solid) solid.render();
  });
}

function labTransforms() {
  const form = formOf();
  field(form, "degrees", "Anticlockwise rotation about +z (degrees)", 90, "1");
  const strip = dragStrip("Drag to set the rotation from 0 to 180 degrees.", (fraction) => {
    form.querySelector("[name='degrees']").value = geo.formatNumber(mapRange(fraction, 0, 180), 1);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  const draw = () => {
    const degrees = numberValue(form, "degrees");
    const rotated = geo.rotateXy([4, 0, 0], degrees);
    const svg = svgRoot();
    const origin = [80, 220];
    const scale = 40;
    const place = (point) => [origin[0] + point[0] * scale, origin[1] - point[1] * scale];
    line(svg, origin[0], origin[1], origin[0] + 220, origin[1], GREY, 1);
    line(svg, origin[0], origin[1], origin[0], origin[1] - 200, GREY, 1);
    const start = place([4, 0]);
    const end = place(rotated);
    line(svg, origin[0], origin[1], start[0], start[1], GREY, 2);
    line(svg, origin[0], origin[1], end[0], end[1], CYAN, 3);
    text(svg, 16, 28, "The grey vector is (4, 0) m. Cyan is the rotated vector.", INK, 14);
    say([
      `Rotated point = (${geo.formatNumber(rotated[0], 4)}, ${geo.formatNumber(rotated[1], 4)}) m.`,
      "The matrix is [[cos, -sin], [sin, cos]], with the angle from +x toward +y.",
      "That is the right-hand rule: the thumb points toward +z, out of the page.",
    ].join("\n"));
  };
  watch(form, draw);
}

function labIntersection() {
  const form = formOf();
  field(form, "height", "Line start height, y (m)", 5, "0.1");
  field(form, "slope", "Direction component in y", -1, "0.1");
  const strip = dragStrip("Drag to set the start height from 0 to 8 m.", (fraction) => {
    form.querySelector("[name='height']").value = geo.formatNumber(mapRange(fraction, 0, 8), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  let solid = null;
  const draw = () => {
    const height = numberValue(form, "height");
    const slope = numberValue(form, "slope");
    const origin = [0, height, 0];
    const direction = [1, slope, 0];
    const svg = svgRoot();
    try {
      const hit = geo.linePlaneIntersection(origin, direction, [0, 0, 0], [0, 1, 0]);
      if (svg) {
        const place = (point) => [80 + point[0] * 60, 240 - point[1] * 28];
        line(svg, 40, 240, 560, 240, GREY, 2);
        const start = place(origin);
        const far = place(geo.add(origin, geo.scale(6, direction)));
        line(svg, start[0], start[1], far[0], far[1], CYAN, 2);
        const spot = place(hit.point);
        svg.append(el("circle", { cx: spot[0], cy: spot[1], r: 5, fill: CYAN }));
        text(svg, 16, 24, "Grey is the floor y = 0. Cyan is the line. The dot is the intersection.", INK, 14);
      }
      say([
        `Parameter t = ${geo.formatNumber(hit.t, 4)}.`,
        `Intersection = (${geo.formatNumber(hit.point[0], 4)}, ${geo.formatNumber(hit.point[1], 4)}, ${geo.formatNumber(hit.point[2], 4)}) m.`,
        "The floor is the plane y = 0, with upward normal (0, 1, 0).",
        "t is a geometric parameter. It is not a time and not a load factor.",
      ].join("\n"));
    } catch (error) {
      say(error.message);
    }
    if (solid) solid.render();
  };
  watch(form, draw);
  mountSolid((THREE, scene) => {
    const height = numberValue(form, "height");
    const slope = numberValue(form, "slope");
    const origin = [0, height, 0];
    const far = geo.add(origin, geo.scale(6, [1, slope, 0]));
    segment(THREE, scene, origin, far, CYAN);
    segment(THREE, scene, [-2, 0, -2], [6, 0, -2], GREY);
    segment(THREE, scene, [6, 0, -2], [6, 0, 2], GREY);
    segment(THREE, scene, [6, 0, 2], [-2, 0, 2], GREY);
    segment(THREE, scene, [-2, 0, 2], [-2, 0, -2], GREY);
  }).then((view) => {
    solid = view;
    if (solid) solid.render();
  });
}

function labCurves() {
  const form = formOf();
  field(form, "t", "Curve parameter t, from 0 to 1", 0.5, "0.01");
  const strip = dragStrip("Drag to move t from 0 to 1 on every curve.", (fraction) => {
    form.querySelector("[name='t']").value = geo.formatNumber(fraction, 3);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  const draw = () => {
    const parameter = Math.min(1, Math.max(0, numberValue(form, "t")));
    const linePoint = [4 * parameter, 0, 0];
    const circle = [5 * Math.cos(parameter * Math.PI), 5 * Math.sin(parameter * Math.PI), 0];
    const bezier = geo.bezierQuadratic(geo.BEZIER, parameter);
    const spline = geo.bsplineQuadraticSegment(geo.BEZIER, parameter);
    const svg = svgRoot();
    const place = (point) => [40 + point[0] * 70, 250 - point[1] * 40];
    const samples = 40;
    const drawCurve = (fn, color) => {
      let previous = null;
      for (let step = 0; step <= samples; step += 1) {
        const current = place(fn(step / samples));
        if (previous) line(svg, previous[0], previous[1], current[0], current[1], color, 2);
        previous = current;
      }
    };
    drawCurve((t) => [4 * t, 0, 0], GREY);
    drawCurve((t) => [5 * Math.cos(t * Math.PI), 5 * Math.sin(t * Math.PI), 0], INK);
    drawCurve((t) => geo.bezierQuadratic(geo.BEZIER, t), CYAN);
    drawCurve((t) => geo.bsplineQuadraticSegment(geo.BEZIER, t), SAND);
    for (const point of [linePoint, circle, bezier, spline]) {
      const spot = place(point);
      svg.append(el("circle", { cx: spot[0], cy: spot[1], r: 4, fill: CYAN }));
    }
    text(svg, 16, 24, "Grey line, ink semicircle, cyan Bezier, sand quadratic B-spline.", INK, 14);
    say([
      `Line (4t, 0) = (${geo.formatNumber(linePoint[0], 3)}, 0) m.`,
      `Semicircle of radius 5 m = (${geo.formatNumber(circle[0], 3)}, ${geo.formatNumber(circle[1], 3)}) m.`,
      `Bezier y = ${geo.formatNumber(bezier[1], 3)} m. B-spline y = ${geo.formatNumber(spline[1], 3)} m.`,
      "The control point is at y = 4 m. Neither curve is required to pass through it.",
    ].join("\n"));
  };
  watch(form, draw);
}

function labCurvature() {
  const form = formOf();
  field(form, "rise", "Parabola rise h (m), span fixed at 8 m", 2, "0.1");
  const strip = dragStrip("Drag to set the rise from 0.5 to 4 m.", (fraction) => {
    form.querySelector("[name='rise']").value = geo.formatNumber(mapRange(fraction, 0.5, 4), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  const draw = () => {
    const rise = numberValue(form, "rise");
    const kappa = geo.parabolaCrownCurvature(geo.ARCH_SPAN_M, rise);
    const svg = svgRoot();
    const place = (x, y) => [40 + x * 60, 260 - y * 50];
    let previous = null;
    for (let step = 0; step <= 32; step += 1) {
      const x = (geo.ARCH_SPAN_M * step) / 32;
      const current = place(x, geo.parabolaHeight(x, geo.ARCH_SPAN_M, rise));
      if (previous) line(svg, previous[0], previous[1], current[0], current[1], CYAN, 2);
      previous = current;
    }
    const crown = place(4, geo.parabolaHeight(4, geo.ARCH_SPAN_M, rise));
    line(svg, crown[0] - 30, crown[1], crown[0] + 30, crown[1], INK, 2);
    line(svg, crown[0], crown[1], crown[0], crown[1] + 40, SAND, 2);
    text(svg, 16, 24, "Ink is the tangent at the crown. Sand points toward the centre of curvature.", INK, 14);
    say([
      `Crown height = ${geo.formatNumber(geo.parabolaHeight(4, geo.ARCH_SPAN_M, rise), 4)} m.`,
      `Curvature magnitude = ${geo.formatNumber(kappa, 4)} per metre. Radius of curvature = ${geo.formatNumber(1 / kappa, 4)} m.`,
      "At the crown the slope is zero, so the curvature magnitude is |y''| = 8h/L^2.",
      "Curvature describes the shape. It does not by itself give a thrust or a stress.",
    ].join("\n"));
  };
  watch(form, draw);
}

function shellLines(THREE, scene, rise, divisions, color) {
  const mesh = geo.surfaceMesh(divisions, divisions, rise);
  const width = divisions + 1;
  for (let row = 0; row <= divisions; row += 1) {
    const points = [];
    for (let column = 0; column <= divisions; column += 1) points.push(mesh.nodes[row * width + column]);
    polyline(THREE, scene, points, color);
  }
  for (let column = 0; column <= divisions; column += 1) {
    const points = [];
    for (let row = 0; row <= divisions; row += 1) points.push(mesh.nodes[row * width + column]);
    polyline(THREE, scene, points, color);
  }
}

function labSurfaces() {
  const form = formOf();
  field(form, "rise", "Shell rise h (m)", 1.2, "0.05");
  const strip = dragStrip("Drag to set the rise from 0.2 to 2.4 m.", (fraction) => {
    form.querySelector("[name='rise']").value = geo.formatNumber(mapRange(fraction, 0.2, 2.4), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  let solid = null;
  const draw = () => {
    const rise = numberValue(form, "rise");
    const crown = geo.shellCrownCurvature(rise);
    const svg = svgRoot();
    if (svg) {
      const place = (x, y) => [80 + (x + 4) * 60, 250 - y * 70];
      let previous = null;
      for (let step = 0; step <= 40; step += 1) {
        const x = -4 + (8 * step) / 40;
        const current = place(x, geo.shellHeight(x, 0, rise));
        if (previous) line(svg, previous[0], previous[1], current[0], current[1], CYAN, 2);
        previous = current;
      }
      text(svg, 16, 24, "Section at z = 0 from the shell equation. The wireframe is the same function.", INK, 14);
    }
    say([
      `Crown height = ${geo.formatNumber(geo.shellHeight(0, 0, rise), 4)} m.`,
      `k1 = ${geo.formatNumber(crown.k1, 4)} per metre, k2 = ${geo.formatNumber(crown.k2, 4)} per metre.`,
      `K = ${geo.formatNumber(crown.K, 4)} per square metre. H = (k1 + k2) / 2 = ${geo.formatNumber(crown.H, 4)} per metre.`,
      "Both principal curvatures have the same sign, so the crown is an elliptic point.",
      "These curvatures are from the equation at the crown. They are not read off the wireframe.",
    ].join("\n"));
    if (solid) solid.render();
  };
  watch(form, draw);
  mountSolid((THREE, scene) => {
    shellLines(THREE, scene, numberValue(form, "rise"), 8, CYAN);
  }).then((view) => {
    solid = view;
    if (solid) solid.render();
  });
}

function labNormals() {
  const form = formOf();
  field(form, "x", "Plan coordinate x (m)", 0, "0.1");
  field(form, "z", "Plan coordinate z (m)", 0, "0.1");
  const strip = dragStrip("Drag to move x from -3 to 3 m. z stays in the number field.", (fraction) => {
    form.querySelector("[name='x']").value = geo.formatNumber(mapRange(fraction, -3, 3), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  let solid = null;
  const draw = () => {
    const x = numberValue(form, "x");
    const z = numberValue(form, "z");
    const point = geo.shellPoint(x, z);
    const normal = geo.shellNormal(x, z);
    const svg = svgRoot();
    if (svg) {
      const place = (px, py) => [80 + (px + 4) * 60, 250 - py * 70];
      let previous = null;
      for (let step = 0; step <= 32; step += 1) {
        const sample = -4 + (8 * step) / 32;
        const current = place(sample, geo.shellHeight(sample, 0));
        if (previous) line(svg, previous[0], previous[1], current[0], current[1], GREY, 2);
        previous = current;
      }
      const spot = place(point[0], point[1]);
      const tip = place(point[0] + normal[0], point[1] + normal[1]);
      line(svg, spot[0], spot[1], tip[0], tip[1], CYAN, 3);
      text(svg, 16, 24, "Section at z = 0. Cyan is the normal projected into x and y.", INK, 14);
    }
    say([
      `Point = (${geo.formatNumber(point[0], 3)}, ${geo.formatNumber(point[1], 3)}, ${geo.formatNumber(point[2], 3)}) m.`,
      `Upward unit normal = (${geo.formatNumber(normal[0], 4)}, ${geo.formatNumber(normal[1], 4)}, ${geo.formatNumber(normal[2], 4)}).`,
      "At the crown the normal is (0, 1, 0). Away from the crown it leans.",
      "A normal on the smooth surface is not the same object as a normal averaged from mesh faces.",
    ].join("\n"));
    if (solid) solid.render();
  };
  watch(form, draw);
  mountSolid((THREE, scene) => {
    const x = numberValue(form, "x");
    const z = numberValue(form, "z");
    shellLines(THREE, scene, geo.SHELL_RISE_M, 6, GREY);
    const point = geo.shellPoint(x, z);
    const normal = geo.shellNormal(x, z);
    segment(THREE, scene, point, geo.add(point, geo.scale(1.5, normal)), CYAN);
  }).then((view) => {
    solid = view;
    if (solid) solid.render();
  });
}

function labArch() {
  const form = formOf();
  field(form, "span", "Span L (m)", 8, "0.1");
  field(form, "rise", "Rise h (m)", 2, "0.1");
  const strip = dragStrip("Drag to set the rise from 0.5 to 4 m.", (fraction) => {
    form.querySelector("[name='rise']").value = geo.formatNumber(mapRange(fraction, 0.5, 4), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  const draw = () => {
    const span = numberValue(form, "span");
    const rise = numberValue(form, "rise");
    const radius = geo.circularArchRadius(span, rise);
    const kappa = geo.parabolaCrownCurvature(span, rise);
    const svg = svgRoot();
    const place = (x, y) => [30 + (x / span) * 520, 250 - y * 40];
    let previous = null;
    for (let step = 0; step <= 40; step += 1) {
      const x = (span * step) / 40;
      const current = place(x, geo.parabolaHeight(x, span, rise));
      if (previous) line(svg, previous[0], previous[1], current[0], current[1], CYAN, 2);
      previous = current;
    }
    const centreY = rise - radius;
    previous = null;
    for (let step = 0; step <= 40; step += 1) {
      const x = (span * step) / 40;
      const inside = radius * radius - (x - span / 2) ** 2;
      if (inside < 0) continue;
      const y = centreY + Math.sqrt(inside);
      const current = place(x, y);
      if (previous) line(svg, previous[0], previous[1], current[0], current[1], SAND, 2);
      previous = current;
    }
    text(svg, 16, 24, "Cyan is the parabola. Sand is the circular arc of the same span and rise.", INK, 14);
    say([
      `Circular radius R = ( (L/2)^2 + h^2 ) / (2h) = ${geo.formatNumber(radius, 4)} m.`,
      `Parabola crown curvature = ${geo.formatNumber(kappa, 4)} per metre.`,
      "Same span and rise do not make the same curve. The sand arc and the cyan parabola separate between the supports.",
      "This is a geometric comparison. It is not an arch thrust.",
    ].join("\n"));
  };
  watch(form, draw);
}

function labTopology() {
  const form = formOf();
  field(form, "n", "Divisions along x and along z", 4, "1");
  const strip = dragStrip("Drag to set the divisions from 1 to 8.", (fraction) => {
    form.querySelector("[name='n']").value = String(Math.round(mapRange(fraction, 1, 8)));
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  const draw = () => {
    const divisions = numberValue(form, "n");
    const mesh = geo.surfaceMesh(divisions, divisions);
    const counts = geo.meshCounts(mesh.nodes, mesh.triangles);
    const svg = svgRoot();
    const place = (node) => [320 + node[0] * 50, 180 + node[2] * 40 - node[1] * 20];
    for (const triangle of mesh.triangles) {
      const corners = triangle.map((index) => place(mesh.nodes[index]));
      line(svg, corners[0][0], corners[0][1], corners[1][0], corners[1][1], GREY, 1);
      line(svg, corners[1][0], corners[1][1], corners[2][0], corners[2][1], GREY, 1);
      line(svg, corners[2][0], corners[2][1], corners[0][0], corners[0][1], GREY, 1);
    }
    const first = mesh.triangles[0].map((index) => place(mesh.nodes[index]));
    line(svg, first[0][0], first[0][1], first[1][0], first[1][1], CYAN, 2);
    line(svg, first[1][0], first[1][1], first[2][0], first[2][1], CYAN, 2);
    line(svg, first[2][0], first[2][1], first[0][0], first[0][1], CYAN, 2);
    say([
      `Nodes V = ${counts.vertices}. Edges E = ${counts.edges}. Triangles F = ${counts.faces}.`,
      `V - E + F = ${counts.euler}. For this disk of triangles, that value is 1.`,
      "Cyan marks triangle 1. Its three node ids are the connectivity, not the coordinates.",
      "The same connectivity could sit on a different surface. Topology is not the shape.",
    ].join("\n"));
  };
  watch(form, draw);
}

function labQuality() {
  const form = formOf();
  field(form, "x", "Third node x (m)", 0, "0.01");
  field(form, "y", "Third node y (m)", 1, "0.01");
  const state = { x: 0, y: 1 };
  const draw = () => {
    state.x = numberValue(form, "x");
    state.y = numberValue(form, "y");
    const metrics = geo.triangleMetrics([0, 0], [1, 0], [state.x, state.y]);
    const svg = svgRoot();
    const place = (point) => [120 + point[0] * 180, 240 - point[1] * 180];
    const corners = [[0, 0], [1, 0], [state.x, state.y]].map(place);
    const colour = metrics.jacobian < 0 ? SAND : CYAN;
    line(svg, corners[0][0], corners[0][1], corners[1][0], corners[1][1], colour, 2);
    line(svg, corners[1][0], corners[1][1], corners[2][0], corners[2][1], colour, 2);
    line(svg, corners[2][0], corners[2][1], corners[0][0], corners[0][1], colour, 2);
    text(svg, 16, 24, "Drag the free node. Sand means a negative Jacobian.", INK, 14);
    say([
      `Edge aspect ratio (longest / shortest) = ${geo.formatNumber(metrics.aspect, 3)}.`,
      `Angles = ${geo.formatNumber(metrics.min_deg, 2)} degrees to ${geo.formatNumber(metrics.max_deg, 2)} degrees.`,
      `Equiangular skewness = ${geo.formatNumber(metrics.skew, 3)}. Jacobian det = ${geo.formatNumber(metrics.jacobian, 4)}.`,
      "A positive Jacobian only says the node order is anticlockwise. It does not say the triangle is well shaped.",
      "None of these numbers is a finite-element error.",
    ].join("\n"));
  };
  const svgHost = document.querySelector("#plot");
  svgHost.addEventListener("pointerdown", (event) => {
    const rect = svgHost.getBoundingClientRect();
    const viewX = ((event.clientX - rect.left) / rect.width) * 640;
    const viewY = ((event.clientY - rect.top) / rect.height) * 280;
    const x = (viewX - 120) / 180;
    const y = (240 - viewY) / 180;
    form.querySelector("[name='x']").value = geo.formatNumber(x, 3);
    form.querySelector("[name='y']").value = geo.formatNumber(y, 3);
    form.dispatchEvent(new Event("input"));
  });
  watch(form, draw);
}

function labGmsh() {
  const form = formOf();
  field(form, "nx", "Divisions in x", 4, "1");
  field(form, "nz", "Divisions in z", 3, "1");
  const strip = dragStrip("Drag to set the x divisions from 1 to 8.", (fraction) => {
    form.querySelector("[name='nx']").value = String(Math.round(mapRange(fraction, 1, 8)));
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  const draw = () => {
    const nx = numberValue(form, "nx");
    const nz = numberValue(form, "nz");
    const mesh = geo.surfaceMesh(nx, nz);
    const counts = geo.meshCounts(mesh.nodes, mesh.triangles);
    const file = geo.writeMsh(mesh.nodes, mesh.triangles, "shell");
    const head = file.split("\n").slice(0, 12).join("\n");
    const svg = svgRoot();
    if (svg) {
      const place = (node) => [320 + node[0] * 50, 180 + node[2] * 36 - node[1] * 18];
      for (const triangle of mesh.triangles) {
        const corners = triangle.map((index) => place(mesh.nodes[index]));
        line(svg, corners[0][0], corners[0][1], corners[1][0], corners[1][1], CYAN, 1);
        line(svg, corners[1][0], corners[1][1], corners[2][0], corners[2][1], CYAN, 1);
        line(svg, corners[2][0], corners[2][1], corners[0][0], corners[0][1], CYAN, 1);
      }
      text(svg, 16, 24, "The lines are the structured mesh. The file text is the same nodes and triangles.", INK, 14);
    }
    say([
      "This page does not run Gmsh. The mesh is the structured triangulation in geometry.js.",
      `Nodes ${counts.vertices}, triangles ${counts.faces}, edges ${counts.edges}, V - E + F = ${counts.euler}.`,
      "The text below is the start of an MSH 4.1 file written by this page. Element type 2 is a three-node triangle.",
      "Physical group 1 is named shell. A physical group is a label. It is not a material and not a load.",
      head,
    ].join("\n"));
  };
  watch(form, draw);
}

function labShell() {
  const form = formOf();
  field(form, "rise", "Rise h (m)", 1.2, "0.05");
  field(form, "n", "Divisions along each plan side", 4, "1");
  const strip = dragStrip("Drag to set the rise from 0.4 to 2.4 m.", (fraction) => {
    form.querySelector("[name='rise']").value = geo.formatNumber(mapRange(fraction, 0.4, 2.4), 2);
    form.dispatchEvent(new Event("input"));
  });
  form.after(strip);
  let solid = null;
  const draw = () => {
    const rise = numberValue(form, "rise");
    const divisions = numberValue(form, "n");
    const mesh = geo.surfaceMesh(divisions, divisions, rise);
    const counts = geo.meshCounts(mesh.nodes, mesh.triangles);
    const curve = geo.shellCrownCurvature(rise);
    const svg = svgRoot();
    if (svg) {
      const place = (node) => [320 + node[0] * 50, 200 + node[2] * 28 - node[1] * 24];
      for (const triangle of mesh.triangles) {
        const corners = triangle.map((index) => place(mesh.nodes[index]));
        line(svg, corners[0][0], corners[0][1], corners[1][0], corners[1][1], CYAN, 1);
        line(svg, corners[1][0], corners[1][1], corners[2][0], corners[2][1], CYAN, 1);
        line(svg, corners[2][0], corners[2][1], corners[0][0], corners[0][1], CYAN, 1);
      }
      text(svg, 16, 24, "Plan projection of the same mesh. This drawing does not need WebGL.", INK, 14);
    }
    const gap = geo.chordError((geo.SHELL_HALF_X_M * 2) / divisions, rise);
    const coarseGap = geo.chordError((geo.SHELL_HALF_X_M * 2) / geo.COARSE_NU, rise);
    const quality = geo.meshQualitySummary(mesh.nodes, mesh.triangles);
    say([
      `Crown y = ${geo.formatNumber(geo.shellHeight(0, 0, rise), 4)} m. Upward normal y-component = ${geo.formatNumber(geo.shellNormal(0, 0, rise)[1], 4)}.`,
      `k1 = ${geo.formatNumber(curve.k1, 4)} /m, k2 = ${geo.formatNumber(curve.k2, 4)} /m, K = ${geo.formatNumber(curve.K, 4)} /m^2, H = ${geo.formatNumber(curve.H, 4)} /m.`,
      `This mesh: ${counts.vertices} nodes, ${counts.faces} triangles. Chord gap = ${geo.formatNumber(gap, 4)} m.`,
      `Smallest angle ${geo.formatNumber(quality.min_angle_deg, 2)} degrees. Largest edge aspect ${geo.formatNumber(quality.max_aspect, 4)}. Smallest plan Jacobian ${geo.formatNumber(quality.min_plan_jacobian, 4)} m^2.`,
      `The stored coarse division of ${geo.COARSE_NU} has chord gap ${geo.formatNumber(coarseGap, 4)} m at this rise.`,
      "The smaller gap is a closer geometric polyline. It is not evidence that a later stress analysis has converged.",
      "This shell is an educational surface. It is not a ShellForm model.",
    ].join("\n"));
    if (solid) solid.render();
  };
  watch(form, draw);
  mountSolid((THREE, scene) => {
    const rise = numberValue(form, "rise");
    const divisions = numberValue(form, "n");
    shellLines(THREE, scene, rise, divisions, CYAN);
    const crown = geo.shellPoint(0, 0, rise);
    segment(THREE, scene, crown, geo.add(crown, [0, 1.2, 0]), INK);
  }).then((view) => {
    solid = view;
    if (solid) solid.render();
  });
}

const LABS = {
  coordinates: labCoordinates,
  transforms: labTransforms,
  intersection: labIntersection,
  curves: labCurves,
  curvature: labCurvature,
  surfaces: labSurfaces,
  normals: labNormals,
  arch: labArch,
  topology: labTopology,
  quality: labQuality,
  gmsh: labGmsh,
  shell: labShell,
};

const id = document.body?.dataset.lab;
if (id && LABS[id]) LABS[id]();

if (typeof document !== "undefined") mountLaboratory(document);
