import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { HOLD, constrain, countState, dot, sectionState, simulate, step } from "./balance.js";

const GREY = 0x9aa3ab;
const CYAN = 0x22d3ee;
const SAND = 0xc6b59a;
const INK = 0xecebe8;
const AXIS = 0x6b6a66;
const MEMBER = 0x8a8680;
const BLOCK = 0x9aa3ab;
const FAINT = 0x3a3c42;
const PAINT = { member: MEMBER, block: BLOCK, sand: SAND, faint: FAINT };

function arrowGroup(color) {
  const material = new THREE.MeshBasicMaterial({ color });
  const shaft = new THREE.Mesh(new THREE.CylinderGeometry(0.018, 0.018, 1, 10), material);
  shaft.geometry.translate(0, 0.5, 0);
  const head = new THREE.Mesh(new THREE.ConeGeometry(0.055, 0.16, 12), material);
  const group = new THREE.Group();
  group.add(shaft, head);
  group.visible = false;
  return group;
}

function aim(group, vector) {
  const length = Math.hypot(vector[0], vector[1], vector[2]);
  if (length < 1e-4) {
    group.visible = false;
    return;
  }
  group.visible = true;
  const direction = new THREE.Vector3(vector[0] / length, vector[1] / length, vector[2] / length);
  group.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), direction);
  const headLength = Math.min(0.18, length * 0.3);
  const shaft = group.children[0];
  const head = group.children[1];
  shaft.scale.set(1, Math.max(length - headLength, 0.001), 1);
  head.scale.set(1, headLength / 0.16, 1);
  head.position.set(0, length - headLength * 0.5, 0);
}

function ringGeometry(center, radius) {
  const points = [];
  for (let i = 0; i <= 72; i++) {
    const angle = (i / 72) * Math.PI * 2;
    points.push(new THREE.Vector3(
      center[0],
      center[1] + Math.cos(angle) * radius,
      center[2] + Math.sin(angle) * radius,
    ));
  }
  return new THREE.BufferGeometry().setFromPoints(points);
}

function axisLine(from, to) {
  const geometry = new THREE.BufferGeometry().setFromPoints([
    new THREE.Vector3(...from),
    new THREE.Vector3(...to),
  ]);
  return new THREE.Line(geometry, new THREE.LineBasicMaterial({
    color: AXIS,
    transparent: true,
    opacity: 0.55,
  }));
}

function unitOf(vector) {
  const length = Math.hypot(vector[0], vector[1], vector[2]);
  if (length < 1e-8) return [0, 0, 0];
  return [vector[0] / length, vector[1] / length, vector[2] / length];
}

function tube(from, to, radius, color, basic) {
  const delta = [to[0] - from[0], to[1] - from[1], to[2] - from[2]];
  const length = Math.hypot(delta[0], delta[1], delta[2]);
  if (length < 1e-4) return null;
  const material = basic
    ? new THREE.MeshBasicMaterial({ color })
    : new THREE.MeshLambertMaterial({ color });
  const mesh = new THREE.Mesh(new THREE.CylinderGeometry(radius, radius, length, 12), material);
  mesh.quaternion.setFromUnitVectors(
    new THREE.Vector3(0, 1, 0),
    new THREE.Vector3(delta[0] / length, delta[1] / length, delta[2] / length),
  );
  mesh.position.set((from[0] + to[0]) / 2, (from[1] + to[1]) / 2, (from[2] + to[2]) / 2);
  return mesh;
}

function slab(from, to, thickness) {
  const delta = [to[0] - from[0], to[1] - from[1], to[2] - from[2]];
  const length = Math.hypot(delta[0], delta[1], delta[2]);
  if (length < 1e-4 || thickness < 0.01) return null;
  const mesh = new THREE.Mesh(
    new THREE.BoxGeometry(Math.max(thickness, 0.02), length, 0.16),
    new THREE.MeshLambertMaterial({ color: MEMBER }),
  );
  const dir = new THREE.Vector3(delta[0] / length, delta[1] / length, delta[2] / length);
  const side = new THREE.Vector3(-dir.y, dir.x, 0);
  if (side.lengthSq() < 1e-8) side.set(1, 0, 0);
  side.normalize();
  if (side.y < 0) side.negate();
  const face = new THREE.Vector3().crossVectors(side, dir).normalize();
  mesh.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(side, dir, face));
  const mid = new THREE.Vector3((from[0] + to[0]) / 2, (from[1] + to[1]) / 2, (from[2] + to[2]) / 2);
  if (Math.abs(dir.y) < 0.35) mid.addScaledVector(side, thickness * 0.5);
  mesh.position.copy(mid);
  return mesh;
}

function solid(width, height, depth, at, color) {
  const mesh = new THREE.Mesh(
    new THREE.BoxGeometry(width, height, depth),
    new THREE.MeshLambertMaterial({ color }),
  );
  mesh.position.set(at[0], at[1], at[2]);
  return mesh;
}

function sagDirection(axis) {
  const u = unitOf(axis);
  const down = [0, -1, 0];
  const drop = dot(down, u);
  const sag = [down[0] - u[0] * drop, down[1] - u[1] * drop, down[2] - u[2] * drop];
  return unitOf(sag[0] === 0 && sag[1] === 0 && sag[2] === 0 ? [0, 0, -1] : sag);
}

function droop(end) {
  const group = new THREE.Group();
  const u = unitOf(end);
  const sag = sagDirection(end);
  const length = Math.hypot(end[0], end[1], end[2]);
  const steps = 8;
  let previous = [u[0] * length * 0.02, u[1] * length * 0.02, u[2] * length * 0.02];
  for (let i = 1; i <= steps; i++) {
    const t = i / steps;
    const amount = Math.sin(Math.PI * t) * 0.45;
    const point = [
      u[0] * length * t + sag[0] * amount,
      u[1] * length * t + sag[1] * amount,
      u[2] * length * t + sag[2] * amount,
    ];
    const piece = tube(previous, point, 0.012, SAND, true);
    if (piece) group.add(piece);
    previous = point;
  }
  return group;
}

function rail(radius) {
  const points = [];
  for (let i = 0; i <= 64; i++) {
    const angle = (i / 64) * Math.PI * 2;
    points.push(new THREE.Vector3(Math.cos(angle) * radius, Math.sin(angle) * radius, 0));
  }
  return new THREE.LineLoop(
    new THREE.BufferGeometry().setFromPoints(points),
    new THREE.LineBasicMaterial({ color: AXIS, transparent: true, opacity: 0.45 }),
  );
}

export function createStage(container) {
  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
  renderer.setClearColor(0x09090a, 1);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  container.appendChild(renderer.domElement);

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(42, 1, 0.05, 40);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enablePan = false;
  controls.enableDamping = false;
  controls.minDistance = 1.4;
  controls.maxDistance = 8;
  controls.target.set(0, 0, 0);

  scene.add(new THREE.HemisphereLight(0xf4f3ef, 0x14161a, 0.85));
  const key = new THREE.DirectionalLight(0xffffff, 1.15);
  key.position.set(3, 5, 2);
  scene.add(key);

  const axes = [
    axisLine([-0.7, 0, 0], [0.7, 0, 0]),
    axisLine([0, -0.7, 0], [0, 0.7, 0]),
    axisLine([0, 0, -0.7], [0, 0, 0.7]),
  ];
  for (const axis of axes) scene.add(axis);

  const point = new THREE.Mesh(
    new THREE.SphereGeometry(0.065, 24, 16),
    new THREE.MeshLambertMaterial({ color: INK }),
  );
  const home = new THREE.Mesh(
    new THREE.SphereGeometry(0.04, 16, 12),
    new THREE.MeshBasicMaterial({ color: AXIS }),
  );
  scene.add(point, home);

  const fixedArrows = [0, 1, 2].map(() => {
    const group = arrowGroup(GREY);
    scene.add(group);
    return group;
  });
  const studentArrow = arrowGroup(CYAN);
  const leftoverArrow = arrowGroup(SAND);
  const reactionArrows = [0, 1, 2, 3].map(() => arrowGroup(CYAN));
  scene.add(studentArrow, leftoverArrow, ...reactionArrows);

  const handle = new THREE.Mesh(
    new THREE.SphereGeometry(0.08, 20, 14),
    new THREE.MeshBasicMaterial({ color: CYAN }),
  );
  scene.add(handle);

  const members = new THREE.Group();
  scene.add(members);
  const wheelMaterial = new THREE.MeshLambertMaterial({ color: GREY });
  const wheels = new THREE.Group();
  const wheelGeo = new THREE.CylinderGeometry(0.08, 0.08, 0.05, 16);
  for (const side of [-1, 1]) {
    const wheel = new THREE.Mesh(wheelGeo, wheelMaterial);
    wheel.rotation.x = Math.PI / 2;
    wheel.position.set(0, -0.2, side * 0.13);
    wheels.add(wheel);
  }
  const axle = new THREE.Mesh(new THREE.CylinderGeometry(0.02, 0.02, 0.22, 8), wheelMaterial);
  axle.rotation.x = Math.PI / 2;
  axle.position.set(0, -0.2, 0);
  wheels.add(axle);
  wheels.visible = false;
  point.add(wheels);

  let ring = null;
  let currentRoom = null;
  let student = [0.4, 0, 0];
  let onStudent = () => {};
  let flying = false;
  let flight = 0;

  const raycaster = new THREE.Raycaster();
  const pointer = new THREE.Vector2();
  const plane = new THREE.Plane();
  const hit = new THREE.Vector3();
  const planeNormal = new THREE.Vector3();
  let dragging = false;

  function emptyMembers() {
    while (members.children.length) {
      const child = members.children[0];
      members.remove(child);
      child.traverse((node) => {
        if (node.geometry) node.geometry.dispose();
        if (node.material && node.material.dispose) node.material.dispose();
      });
    }
  }

  function shifted(from, to, amount) {
    const u = unitOf([to[0] - from[0], to[1] - from[1], to[2] - from[2]]);
    return [from[0] + u[0] * amount, from[1] + u[1] * amount, from[2] + u[2] * amount];
  }

  function link(from, to, kind, insetFrom, insetTo) {
    const start = insetFrom ? shifted(from, to, 0.08) : from;
    const end = insetTo ? shifted(to, from, 0.08) : to;
    const bar = tube(start, end, kind === "stick" ? 0.02 : 0.012, MEMBER, kind !== "stick");
    if (bar) members.add(bar);
  }

  function anchorBlock(from, anchor) {
    const u = unitOf([anchor[0] - from[0], anchor[1] - from[1], anchor[2] - from[2]]);
    return solid(0.14, 0.14, 0.14, [
      anchor[0] + u[0] * 0.1,
      anchor[1] + u[1] * 0.1,
      anchor[2] + u[2] * 0.1,
    ], BLOCK);
  }

  function knot(at) {
    const mesh = new THREE.Mesh(
      new THREE.SphereGeometry(0.065, 24, 16),
      new THREE.MeshLambertMaterial({ color: INK }),
    );
    mesh.position.set(at[0], at[1], at[2]);
    return mesh;
  }

  function track(line) {
    const u = unitOf(line.axis);
    return axisLine(
      [line.at[0] + u[0] * line.min, line.at[1] + u[1] * line.min, line.at[2] + u[2] * line.min],
      [line.at[0] + u[0] * line.max, line.at[1] + u[1] * line.max, line.at[2] + u[2] * line.max],
    );
  }

  function drawSpan(room) {
    const kind = room.bars;
    const hung = room.goal.hung;
    if (room.line) members.add(track(room.line));
    if (hung) {
      const seat = hung.at;
      members.add(knot(seat));
      const weight = arrowGroup(GREY);
      weight.position.set(seat[0], seat[1], seat[2]);
      members.add(weight);
      aim(weight, hung.load);
      link(room.goal.anchors[0], seat, kind, true, true);
      link(seat, student, kind, true, true);
      link(student, room.goal.anchors[1], kind, true, true);
      members.add(anchorBlock(seat, room.goal.anchors[0]));
      members.add(anchorBlock(student, room.goal.anchors[1]));
      return;
    }
    for (const anchor of room.goal.anchors) {
      link(anchor, student, kind, false, true);
      members.add(anchorBlock(student, anchor));
    }
  }

  function drawTied(room) {
    const [far, near] = room.feet;
    members.add(knot(room.crown));
    link(far, room.crown, "stick", true, true);
    link(near, room.crown, "stick", true, true);
    link(far, near, "rope", true, true);
    members.add(anchorBlock(room.crown, far));
  }

  function drawMember() {
    const room = currentRoom;
    const live = !!(room && (room.picture === "rope" || room.control === "aim" || room.control === "line"));
    if (!live && members.userData.frozen === room) return;
    emptyMembers();
    wheels.visible = !!(room && room.picture === "roller");
    members.userData.frozen = live ? null : room;
    if (!room || !room.picture) return;
    if (room.picture === "rope" || room.picture === "stick") {
      const aiming = room.control === "aim";
      const axis = aiming ? student : room.goal.axis;
      const u = unitOf(axis);
      const length = room.span;
      const end = [u[0] * length, u[1] * length, u[2] * length];
      const slack = room.picture === "rope" && dot(student, u) < -HOLD;
      if (aiming) members.add(rail(room.span));
      if (slack) {
        members.add(droop(end));
      } else {
        const start = [u[0] * 0.08, u[1] * 0.08, u[2] * 0.08];
        const bar = tube(start, end, room.picture === "stick" ? 0.014 : 0.01, MEMBER, room.picture === "rope");
        if (bar) members.add(bar);
      }
      if (!aiming) {
        members.add(solid(0.16, 0.16, 0.16, [
          end[0] + u[0] * 0.1,
          end[1] + u[1] * 0.1,
          end[2] + u[2] * 0.1,
        ], BLOCK));
      }
      return;
    }
    if (room.picture === "ground") {
      members.add(solid(2.2, 0.1, 1.4, [0, -0.13, 0], 0x3a3c42));
      return;
    }
    if (room.picture === "roller") {
      members.add(solid(3.4, 0.06, 0.55, [0.2, -0.31, 0], 0x3a3c42));
      return;
    }
    if (room.picture === "pin") {
      const ringMesh = new THREE.Mesh(
        new THREE.TorusGeometry(0.18, 0.012, 8, 28),
        new THREE.MeshBasicMaterial({ color: MEMBER }),
      );
      ringMesh.rotation.x = Math.PI / 2;
      members.add(ringMesh);
      const post = tube([0, -0.2, 0], [0, -0.5, 0], 0.018, MEMBER, true);
      if (post) members.add(post);
      members.add(solid(0.7, 0.06, 0.46, [0, -0.56, 0], 0x3a3c42));
      return;
    }
    if (room.picture === "span") drawSpan(room);
    if (room.picture === "tied") drawTied(room);
    if (room.picture === "rib") drawRib(room);
    if (room.picture === "count") drawCount(room);
  }

  function drawRib(room) {
    const state = sectionState(room.goal, student);
    if (room.line) members.add(track(room.line));
    for (const piece of state.slabs) {
      const mesh = slab(piece.from, piece.to, piece.thickness);
      if (mesh) members.add(mesh);
    }
    for (const block of state.blocks || []) {
      members.add(solid(block.size[0], block.size[1], block.size[2], block.at, BLOCK));
    }
    if (state.guide) members.add(axisLine(state.guide[0], state.guide[1]));
    if (state.pile) {
      const scale = 2.8;
      const capY = state.pile.cap * scale;
      const usedY = Math.min(state.pile.used * scale, capY + 0.7);
      const over = state.pile.used > state.pile.cap;
      if (usedY > 0.02) {
        members.add(solid(0.22, usedY, 0.16, [
          state.pile.at[0],
          usedY * 0.5,
          0,
        ], over ? SAND : MEMBER));
      }
      members.add(axisLine(
        [state.pile.at[0] - 0.24, capY, 0],
        [state.pile.at[0] + 0.24, capY, 0],
      ));
    }
  }

  function drawCount(room) {
    const state = countState(room.goal, student);
    if (room.line) members.add(track(room.line));
    for (const piece of state.slabs) {
      const mesh = slab(piece.from, piece.to, piece.thickness);
      if (mesh) members.add(mesh);
    }
    for (const block of state.solids) {
      members.add(solid(block.size[0], block.size[1], block.size[2], block.at, PAINT[block.paint]));
    }
    for (const line of state.lines) members.add(axisLine(line.from, line.to));
  }

  function jointAt() {
    if (currentRoom && currentRoom.picture === "rib") {
      return sectionState(currentRoom.goal, student).loadPoint;
    }
    if (currentRoom && currentRoom.control === "line") return student;
    return [0, 0, 0];
  }

  function park(group, at) {
    group.position.set(at[0], at[1], at[2]);
  }

  function hideReactions() {
    for (const group of reactionArrows) group.visible = false;
  }

  function placeHandle() {
    const length = Math.hypot(student[0], student[1], student[2]);
    if (length < 1e-4) handle.position.set(0, 0, 0);
    else handle.position.set(student[0], student[1], student[2]);
  }

  function drawStudent() {
    const along = currentRoom && (currentRoom.control === "aim" || currentRoom.control === "line");
    if (along) studentArrow.visible = false;
    else aim(studentArrow, student);
    const at = jointAt();
    park(studentArrow, at);
    park(leftoverArrow, at);
    for (const group of fixedArrows) park(group, at);
    placeHandle();
    if (currentRoom && currentRoom.control === "line") place([0, 0, 0]);
    home.visible = !(currentRoom && currentRoom.control === "line");
    hideReactions();
    drawMember();
  }

  function resize() {
    const width = container.clientWidth || 1;
    const height = container.clientHeight || 1;
    camera.aspect = width / height;
    camera.updateProjectionMatrix();
    renderer.setSize(width, height, false);
  }

  function ndc(event) {
    const rect = renderer.domElement.getBoundingClientRect();
    pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
    pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
  }

  function pickHandle(event) {
    ndc(event);
    raycaster.setFromCamera(pointer, camera);
    return raycaster.intersectObject(handle, false).length > 0;
  }

  function moveTip(event) {
    if (!currentRoom) return;
    ndc(event);
    raycaster.setFromCamera(pointer, camera);
    camera.getWorldDirection(planeNormal);
    plane.setFromNormalAndCoplanarPoint(planeNormal, handle.position);
    if (!raycaster.ray.intersectPlane(plane, hit)) return;
    const next = constrain([hit.x, hit.y, hit.z], currentRoom);
    if (!next) return;
    student = next;
    onStudent(student);
    drawStudent();
  }

  function onPointerDown(event) {
    if (flying || event.button !== 0) return;
    if (!pickHandle(event)) return;
    dragging = true;
    controls.enabled = false;
    renderer.domElement.setPointerCapture(event.pointerId);
    event.preventDefault();
    event.stopImmediatePropagation();
  }

  function onPointerMove(event) {
    if (!dragging) return;
    moveTip(event);
  }

  function onPointerUp(event) {
    if (!dragging) return;
    dragging = false;
    controls.enabled = true;
    if (renderer.domElement.hasPointerCapture(event.pointerId)) {
      renderer.domElement.releasePointerCapture(event.pointerId);
    }
  }

  renderer.domElement.addEventListener("pointerdown", onPointerDown, true);
  renderer.domElement.addEventListener("pointermove", onPointerMove);
  renderer.domElement.addEventListener("pointerup", onPointerUp);
  renderer.domElement.addEventListener("pointercancel", onPointerUp);

  function nudge(right, up, depth) {
    if (flying || !currentRoom) return;
    const x = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 0);
    const y = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 1);
    const look = new THREE.Vector3();
    camera.getWorldDirection(look);
    const next = new THREE.Vector3(student[0], student[1], student[2]);
    next.addScaledVector(x, right);
    next.addScaledVector(y, up);
    next.addScaledVector(look, depth);
    const locked = constrain([next.x, next.y, next.z], currentRoom);
    if (!locked) return;
    student = locked;
    onStudent(student);
    drawStudent();
  }

  function load(room, vector) {
    cancel();
    currentRoom = room;
    members.userData.frozen = null;
    const next = constrain(vector, room);
    if (next) student = next;
    for (let i = 0; i < fixedArrows.length; i++) {
      const push = room.fixed[i];
      if (push) aim(fixedArrows[i], push);
      else fixedArrows[i].visible = false;
    }
    if (ring) {
      scene.remove(ring);
      ring.geometry.dispose();
      ring = null;
    }
    if (room.goal.type === "reach") {
      ring = new THREE.Line(
        ringGeometry(room.goal.center, room.goal.radius),
        new THREE.LineBasicMaterial({ color: CYAN }),
      );
      scene.add(ring);
    }
    leftoverArrow.visible = false;
    hideReactions();
    const chart = room.picture === "count";
    for (const axis of axes) axis.visible = !chart;
    place([0, 0, 0]);
    camera.position.set(room.view[0], room.view[1], room.view[2]);
    const look = room.look || [0, 0, 0];
    controls.target.set(look[0], look[1], look[2]);
    controls.update();
    drawStudent();
  }

  function showLeftover(force) {
    if (!force) {
      leftoverArrow.visible = false;
      return;
    }
    aim(leftoverArrow, force);
  }

  function showMembers(list) {
    reactionArrows.forEach((group, index) => {
      const item = list && list[index];
      const force = item && item.force;
      if (!force || Math.hypot(force[0], force[1], force[2]) < 1e-4) {
        group.visible = false;
        return;
      }
      park(group, item.at);
      aim(group, force);
    });
  }

  function place(vector) {
    const at = jointAt();
    point.position.set(at[0] + vector[0], at[1] + vector[1], at[2] + vector[2]);
  }

  function fly(force, seconds, stop, onDone) {
    cancel();
    flying = true;
    const reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduced) {
      const frames = simulate(force, seconds);
      let rest = frames[frames.length - 1].p;
      for (const frame of frames) {
        if (stop(frame.p)) {
          rest = frame.p;
          break;
        }
      }
      place(rest);
      flying = false;
      onDone();
      return;
    }
    let state = { p: [0, 0, 0], v: [0, 0, 0] };
    let elapsed = 0;
    let acc = 0;
    let last = performance.now();
    const token = ++flight;
    const tick = (now) => {
      if (token !== flight) return;
      acc += Math.min(0.05, (now - last) / 1000);
      last = now;
      while (acc >= 1 / 60) {
        state = step(state, force, 1 / 60);
        acc -= 1 / 60;
        elapsed += 1 / 60;
        if (stop(state.p) || elapsed >= seconds) {
          place(state.p);
          flying = false;
          onDone();
          return;
        }
      }
      place(state.p);
      requestAnimationFrame(tick);
    };
    requestAnimationFrame(tick);
  }

  function cancel() {
    flight += 1;
    flying = false;
    place([0, 0, 0]);
  }

  function render() {
    controls.update();
    renderer.render(scene, camera);
    requestAnimationFrame(render);
  }

  const observer = new ResizeObserver(resize);
  observer.observe(container);
  resize();
  render();

  return {
    load,
    showLeftover,
    showMembers,
    place,
    fly,
    cancel,
    nudge,
    isFlying: () => flying,
    setStudent(vector) {
      const next = constrain(vector, currentRoom || { control: "free" });
      if (!next) return;
      student = next;
      onStudent(student);
      drawStudent();
    },
    set onStudent(fn) { onStudent = fn; },
    get element() { return renderer.domElement; },
  };
}
