import * as THREE from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { clampArrow, simulate, step } from "./balance.js";

const GREY = 0x9aa3ab;
const CYAN = 0x22d3ee;
const SAND = 0xc6b59a;
const INK = 0xecebe8;
const AXIS = 0x6b6a66;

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

  scene.add(axisLine([-0.7, 0, 0], [0.7, 0, 0]));
  scene.add(axisLine([0, -0.7, 0], [0, 0.7, 0]));
  scene.add(axisLine([0, 0, -0.7], [0, 0, 0.7]));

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
  scene.add(studentArrow, leftoverArrow);

  const handle = new THREE.Mesh(
    new THREE.SphereGeometry(0.08, 20, 14),
    new THREE.MeshBasicMaterial({ color: CYAN }),
  );
  scene.add(handle);

  let ring = null;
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

  function placeHandle() {
    const length = Math.hypot(student[0], student[1], student[2]);
    if (length < 1e-4) handle.position.set(0, 0, 0);
    else handle.position.set(student[0], student[1], student[2]);
  }

  function drawStudent() {
    aim(studentArrow, student);
    placeHandle();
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
    ndc(event);
    raycaster.setFromCamera(pointer, camera);
    camera.getWorldDirection(planeNormal);
    plane.setFromNormalAndCoplanarPoint(planeNormal, handle.position);
    if (!raycaster.ray.intersectPlane(plane, hit)) return;
    student = clampArrow([hit.x, hit.y, hit.z]);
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
    if (flying) return;
    const x = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 0);
    const y = new THREE.Vector3().setFromMatrixColumn(camera.matrixWorld, 1);
    const look = new THREE.Vector3();
    camera.getWorldDirection(look);
    const next = new THREE.Vector3(student[0], student[1], student[2]);
    next.addScaledVector(x, right);
    next.addScaledVector(y, up);
    next.addScaledVector(look, depth);
    student = clampArrow([next.x, next.y, next.z]);
    onStudent(student);
    drawStudent();
  }

  function load(room, vector) {
    cancel();
    student = clampArrow(vector);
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
    point.position.set(0, 0, 0);
    camera.position.set(room.view[0], room.view[1], room.view[2]);
    controls.target.set(0, 0, 0);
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

  function place(vector) {
    point.position.set(vector[0], vector[1], vector[2]);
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
    place,
    fly,
    cancel,
    nudge,
    isFlying: () => flying,
    setStudent(vector) {
      student = clampArrow(vector);
      drawStudent();
    },
    set onStudent(fn) { onStudent = fn; },
    get element() { return renderer.domElement; },
  };
}
