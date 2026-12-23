"""Geometrically linear braced truss with one path-dependent NiTi bar.

Units are newtons, millimetres, and megapascals. Strain is dimensionless.
The diagonal uses niti_update. The other bars are linear-elastic. Direction
cosines stay at the original member axes, so this is material nonlinearity
without geometric nonlinearity.

A trial stress is always computed from the last committed martensite
fraction. The fraction is replaced only after the free degrees of freedom
have converged.
"""

from __future__ import annotations

import math
from dataclasses import dataclass

from .parameters import NiTiParams
from .superelastic import forward_tangent_MPa, niti_update, reverse_tangent_MPa


class ConvergenceError(RuntimeError):
    """The free residual was still above the tolerance when iterations ran out."""


@dataclass(frozen=True)
class BraceModel:
    width_mm: float = 4000.0
    height_mm: float = 3000.0
    elastic_E_MPa: float = 200_000.0
    elastic_area_mm2: float = 2000.0
    brace_area_mm2: float = 100.0
    params: NiTiParams = NiTiParams()

    def nodes(self) -> dict[int, tuple[float, float]]:
        return {
            1: (0.0, 0.0),
            2: (self.width_mm, 0.0),
            3: (0.0, self.height_mm),
            4: (self.width_mm, self.height_mm),
        }


# Node 4 horizontal displacement is imposed. The two base nodes are fixed.
CONTROL_DOF = 6
FREE_DOFS = (4, 5, 7)
MEMBER_ORDER = ("left", "right", "chord", "brace")


def _require_positive(name: str, value: float) -> None:
    if not math.isfinite(value) or value <= 0.0:
        raise ValueError(f"{name} must be positive and finite")


def validate_model(model: BraceModel) -> None:
    _require_positive("width_mm", model.width_mm)
    _require_positive("height_mm", model.height_mm)
    _require_positive("elastic_E_MPa", model.elastic_E_MPa)
    _require_positive("elastic_area_mm2", model.elastic_area_mm2)
    _require_positive("brace_area_mm2", model.brace_area_mm2)
    if model.params.E <= 0.0 or model.params.eps_L <= 0.0:
        raise ValueError("NiTi modulus and transformation strain must be positive")


def member_ends(name: str) -> tuple[int, int]:
    return {"left": (1, 3), "right": (2, 4), "chord": (3, 4), "brace": (1, 4)}[name]


def member_geometry(model: BraceModel, name: str) -> tuple[tuple[float, float, float, float], float, tuple[int, int, int, int]]:
    """Return B, original length, and the four global degrees of freedom.

    B = [-nx, -ny, nx, ny]. Axial strain is B · u_e / L.
    """

    node_i, node_j = member_ends(name)
    nodes = model.nodes()
    x1, y1 = nodes[node_i]
    x2, y2 = nodes[node_j]
    dx = x2 - x1
    dy = y2 - y1
    length = math.hypot(dx, dy)
    if length <= 0.0:
        raise ValueError(f"{name} has zero length")
    nx = dx / length
    ny = dy / length
    dofs = (
        2 * (node_i - 1),
        2 * (node_i - 1) + 1,
        2 * (node_j - 1),
        2 * (node_j - 1) + 1,
    )
    return (-nx, -ny, nx, ny), length, dofs


def _zeros(count: int) -> list[list[float]]:
    return [[0.0 for _ in range(count)] for _ in range(count)]


def _solve(matrix: list[list[float]], rhs: list[float]) -> list[float]:
    size = len(rhs)
    augmented = [matrix[row][:] + [rhs[row]] for row in range(size)]
    for col in range(size):
        pivot = max(range(col, size), key=lambda row: abs(augmented[row][col]))
        if abs(augmented[pivot][col]) <= 1e-14:
            raise ConvergenceError("the free stiffness is singular")
        augmented[col], augmented[pivot] = augmented[pivot], augmented[col]
        scale = augmented[col][col]
        for column in range(col, size + 1):
            augmented[col][column] /= scale
        for row in range(size):
            if row == col:
                continue
            factor = augmented[row][col]
            if factor == 0.0:
                continue
            for column in range(col, size + 1):
                augmented[row][column] -= factor * augmented[col][column]
    return [augmented[row][size] for row in range(size)]


def _submatrix(matrix: list[list[float]], dofs: tuple[int, ...]) -> list[list[float]]:
    return [[matrix[row][col] for col in dofs] for row in dofs]


def assemble(model: BraceModel, displacement: list[float], z_committed: float) -> dict:
    """Trial internal force and stiffness. The committed fraction is not written."""

    validate_model(model)
    if len(displacement) != 8:
        raise ValueError("the truss displacement has eight entries")
    stiffness = _zeros(8)
    force = [0.0] * 8
    members: dict[str, dict[str, float]] = {}
    for name in MEMBER_ORDER:
        b_row, length, dofs = member_geometry(model, name)
        local = [displacement[dof] for dof in dofs]
        strain = sum(component * value for component, value in zip(b_row, local)) / length
        if name == "brace":
            stress, z_trial, tangent = niti_update(strain, z_committed, model.params)
            area = model.brace_area_mm2
        else:
            stress = model.elastic_E_MPa * strain
            z_trial = 0.0
            tangent = model.elastic_E_MPa
            area = model.elastic_area_mm2
        scale = area * tangent / length
        axial = area * stress
        for local_i, global_i in enumerate(dofs):
            force[global_i] += axial * b_row[local_i]
            for local_j, global_j in enumerate(dofs):
                stiffness[global_i][global_j] += scale * b_row[local_i] * b_row[local_j]
        members[name] = {
            "strain": strain,
            "stress_MPa": stress,
            "tangent_MPa": tangent,
            "force_N": axial,
            "z": z_trial,
            "length_mm": length,
            "area_mm2": area,
        }
    return {"stiffness": stiffness, "force": force, "members": members}


def elastic_rank(model: BraceModel) -> float:
    """Determinant of the free block while every bar is still elastic."""

    state = assemble(model, [0.0] * 8, 0.0)
    block = _submatrix(state["stiffness"], FREE_DOFS)
    return _determinant(block)


def _determinant(matrix: list[list[float]]) -> float:
    size = len(matrix)
    copied = [row[:] for row in matrix]
    sign = 1.0
    for col in range(size):
        pivot = max(range(col, size), key=lambda row: abs(copied[row][col]))
        if abs(copied[pivot][col]) <= 1e-18:
            return 0.0
        if pivot != col:
            copied[col], copied[pivot] = copied[pivot], copied[col]
            sign = -sign
        for row in range(col + 1, size):
            factor = copied[row][col] / copied[col][col]
            for column in range(col, size):
                copied[row][column] -= factor * copied[col][column]
    value = sign
    for index in range(size):
        value *= copied[index][index]
    return value


def _residual_norm(force: list[float]) -> float:
    return math.sqrt(sum(force[dof] * force[dof] for dof in FREE_DOFS))


def newton_to_roof(
    model: BraceModel,
    displacement: list[float],
    z_committed: float,
    roof_mm: float,
    *,
    max_iterations: int = 20,
    force_tolerance_N: float = 1e-6,
    correction_tolerance_mm: float = 1e-9,
) -> tuple[list[float], dict, list[float]]:
    """Drive the roof displacement. Returns a new vector and the trial state.

    The caller's displacement and fraction are left unchanged.
    """

    if max_iterations < 1:
        raise ConvergenceError("Newton was given no iterations")
    current = displacement[:]
    current[CONTROL_DOF] = roof_mm
    residuals: list[float] = []
    state: dict | None = None
    for _ in range(max_iterations):
        state = assemble(model, current, z_committed)
        residual = _residual_norm(state["force"])
        residuals.append(residual)
        if residual <= force_tolerance_N:
            return current, state, residuals
        correction = _solve(_submatrix(state["stiffness"], FREE_DOFS), [-state["force"][dof] for dof in FREE_DOFS])
        if math.sqrt(sum(value * value for value in correction)) <= correction_tolerance_mm and residual <= force_tolerance_N:
            return current, state, residuals
        for dof, value in zip(FREE_DOFS, correction):
            current[dof] += value
    raise ConvergenceError(f"Newton stopped at residual {residuals[-1]:.3e} N")


def displace_with_cutback(
    model: BraceModel,
    displacement: list[float],
    z_committed: float,
    roof_mm: float,
    *,
    max_iterations: int = 20,
    max_cutbacks: int = 8,
    force_tolerance_N: float = 1e-6,
) -> tuple[list[float], dict, list[float], int]:
    """Try the full roof step, then halve the remaining gap if Newton fails.

    Nothing is committed here. A raised ConvergenceError means the incoming
    displacement and fraction are still the accepted state.
    """

    start = displacement[CONTROL_DOF]
    gap = roof_mm - start
    attempt_roof = roof_mm
    last_error: ConvergenceError | None = None
    for cutback in range(max_cutbacks + 1):
        try:
            updated, state, residuals = newton_to_roof(
                model,
                displacement,
                z_committed,
                attempt_roof,
                max_iterations=max_iterations,
                force_tolerance_N=force_tolerance_N,
            )
        except ConvergenceError as error:
            last_error = error
            gap *= 0.5
            attempt_roof = start + gap
            continue
        if abs(updated[CONTROL_DOF] - roof_mm) > 1e-8:
            # A cut step reached equilibrium at an intermediate roof position.
            # Continue from that accepted trial only inside this attempt by
            # walking the remaining gap. The caller still commits once.
            walked, state, extra, used = displace_with_cutback(
                model,
                updated,
                z_committed,
                roof_mm,
                max_iterations=max_iterations,
                max_cutbacks=max_cutbacks - cutback,
                force_tolerance_N=force_tolerance_N,
            )
            return walked, state, residuals + extra, cutback + used
        return updated, state, residuals, cutback
    raise ConvergenceError("cutback did not reach the requested roof displacement") from last_error


def roof_targets(amplitude_mm: float, steps_per_leg: int = 6) -> list[float]:
    """0, +A, 0, -A, 0, +A, 0, with equal stations on each leg."""

    if amplitude_mm <= 0.0 or steps_per_leg < 2:
        raise ValueError("amplitude and stations must be positive")
    targets = [0.0]
    for destination in (amplitude_mm, 0.0, -amplitude_mm, 0.0, amplitude_mm, 0.0):
        origin = targets[-1]
        for station in range(1, steps_per_leg + 1):
            targets.append(origin + (destination - origin) * station / steps_per_leg)
    return targets


def _trap(abscissa: list[float], ordinate: list[float]) -> float:
    total = 0.0
    for index in range(1, len(abscissa)):
        total += 0.5 * (ordinate[index] + ordinate[index - 1]) * (abscissa[index] - abscissa[index - 1])
    return total


def run_cyclic(
    model: BraceModel | None = None,
    amplitude_mm: float = 120.0,
    steps_per_leg: int = 6,
) -> dict:
    """Accepted cyclic response. History advances only on a converged roof step."""

    model = BraceModel() if model is None else model
    validate_model(model)
    rank = elastic_rank(model)
    if abs(rank) <= 1e-6:
        raise ConvergenceError("the elastic free block is a mechanism")
    displacement = [0.0] * 8
    z_committed = 0.0
    rows: list[dict] = []

    def record(step: int, state: dict, residuals: list[float], cutbacks: int, iterations: int) -> None:
        brace = state["members"]["brace"]
        rows.append(
            {
                "step": step,
                "roof_mm": displacement[CONTROL_DOF],
                "base_shear_N": state["force"][CONTROL_DOF],
                "support_horizontal_N": state["force"][0] + state["force"][2],
                "residual_N": residuals[-1] if residuals else 0.0,
                "residual_history_N": residuals[:],
                "iterations": iterations,
                "cutbacks": cutbacks,
                "brace_strain": brace["strain"],
                "brace_stress_MPa": brace["stress_MPa"],
                "brace_z": z_committed,
                "brace_tangent_MPa": brace["tangent_MPa"],
                "brace_force_N": brace["force_N"],
                "members": {
                    name: {
                        "strain": state["members"][name]["strain"],
                        "stress_MPa": state["members"][name]["stress_MPa"],
                        "force_N": state["members"][name]["force_N"],
                    }
                    for name in MEMBER_ORDER
                },
                "force_N": state["force"][:],
            }
        )

    initial = assemble(model, displacement, z_committed)
    record(0, initial, [], 0, 0)
    for step, roof in enumerate(roof_targets(amplitude_mm, steps_per_leg)[1:], start=1):
        displacement, state, residuals, cutbacks = displace_with_cutback(model, displacement, z_committed, roof)
        z_committed = state["members"]["brace"]["z"]
        record(step, state, residuals, cutbacks, max(0, len(residuals) - 1))
    return _package(model, amplitude_mm, steps_per_leg, rank, rows)


def _member_work_Nmm(model: BraceModel, rows: list[dict]) -> dict[str, float]:
    works = {}
    for name in MEMBER_ORDER:
        length = member_geometry(model, name)[1]
        area = model.brace_area_mm2 if name == "brace" else model.elastic_area_mm2
        works[name] = area * length * _trap(
            [row["members"][name]["strain"] for row in rows],
            [row["members"][name]["stress_MPa"] for row in rows],
        )
    return works


def _energy_block(model: BraceModel, rows: list[dict]) -> dict:
    structural_Nmm = _trap([row["roof_mm"] for row in rows], [row["base_shear_N"] for row in rows])
    member_Nmm = _member_work_Nmm(model, rows)
    internal_Nmm = sum(member_Nmm.values())
    elastic_Nmm = internal_Nmm - member_Nmm["brace"]
    return {
        "structural": structural_Nmm,
        "brace_material": member_Nmm["brace"],
        "elastic_members": elastic_Nmm,
        "members": member_Nmm,
        "internal_sum": internal_Nmm,
        "imbalance": structural_Nmm - internal_Nmm,
    }


def _joules(block: dict) -> dict:
    return {
        "structural": block["structural"] / 1000.0,
        "brace_material": block["brace_material"] / 1000.0,
        "elastic_members": block["elastic_members"] / 1000.0,
        "internal_sum": block["internal_sum"] / 1000.0,
        "imbalance": block["imbalance"] / 1000.0,
        "members": {name: value / 1000.0 for name, value in block["members"].items()},
    }


def _package(model: BraceModel, amplitude_mm: float, steps_per_leg: int, rank: float, rows: list[dict]) -> dict:
    roofs = [row["roof_mm"] for row in rows]
    shears = [row["base_shear_N"] for row in rows]
    strains = [row["brace_strain"] for row in rows]
    brace_length = member_geometry(model, "brace")[1]
    closed = _energy_block(model, rows)
    peak_index = next(index for index, row in enumerate(rows) if row["roof_mm"] == amplitude_mm)
    peak = _energy_block(model, rows[: peak_index + 1])
    tangents = {row["brace_tangent_MPa"] for row in rows}
    return {
        "assumptions": [
            "geometrically linear truss",
            "pin joints",
            "one-dimensional isothermal rate-independent NiTi brace",
            "linear-elastic chord and columns",
            "displacement control of the top-right horizontal degree of freedom",
            "no fatigue, temperature, or cyclic degradation",
        ],
        "units": {"force": "N", "length": "mm", "stress": "MPa", "energy": "N*mm"},
        "geometry_mm": {"width": model.width_mm, "height": model.height_mm, "brace_length": brace_length},
        "areas_mm2": {"elastic": model.elastic_area_mm2, "brace": model.brace_area_mm2},
        "elastic_E_MPa": model.elastic_E_MPa,
        "amplitude_mm": amplitude_mm,
        "steps_per_leg": steps_per_leg,
        "elastic_free_determinant": rank,
        "rows": rows,
        "energy_Nmm": closed,
        "energy_J": _joules(closed),
        "energy_at_first_peak_J": _joules(peak),
        "peaks": {
            "abs_base_shear_N": max(abs(value) for value in shears),
            "abs_brace_z": max(abs(row["brace_z"]) for row in rows),
            "abs_brace_strain": max(abs(value) for value in strains),
            "roof_mm": max(abs(value) for value in roofs),
        },
        "saw_forward_tangent": any(math.isclose(value, forward_tangent_MPa(model.params), rel_tol=1e-9, abs_tol=1e-6) for value in tangents),
        "saw_reverse_tangent": any(math.isclose(value, reverse_tangent_MPa(model.params), rel_tol=1e-9, abs_tol=1e-6) for value in tangents),
    }


def reaction_balance(force: list[float]) -> tuple[float, float]:
    """Sum of element forces on all eight degrees of freedom. Both should vanish."""

    horizontal = sum(force[index] for index in range(0, 8, 2))
    vertical = sum(force[index] for index in range(1, 8, 2))
    return horizontal, vertical
