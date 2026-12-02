# MIT. Copyright 2026 Syed Nafiz Reja Hasib.
# Teaching model for Course 02. The same relations are in js/barbench.js.
# A straight prismatic bar, uniform axial force, constant modulus.
# Not a frame, not a finite-element model, and not a research result.

"""Axial bar, two-spring chain, and classroom tables for Course 02."""

from __future__ import annotations

import csv
import math
from pathlib import Path

COURSE_ROOT = Path(__file__).resolve().parents[1]
DATA_BARS = COURSE_ROOT / "data" / "bars.csv"
DATA_MATERIALS = COURSE_ROOT / "data" / "materials.csv"

# Classroom values for this course. They are not clauses from a design code
# and they are not measurements from a research specimen.
CLASSROOM_LIMIT_MPA = {
    "steel": 250.0,
    "aluminium": 150.0,
    "timber": 10.0,
}
CLASSROOM_DENSITY_KG_M3 = {
    "steel": 7850.0,
    "aluminium": 2700.0,
    "timber": 500.0,
}

STEEL_TIE = {
    "name": "T1",
    "material": "steel",
    "length_m": 2.4,
    "width_mm": 20.0,
    "depth_mm": 40.0,
    "force_kN": 25.0,
    "young_GPa": 200.0,
}

LOAD_CASES_KN = (5.0, 10.0, 15.0, 20.0, 25.0, 30.0)

# Elongations below are the teaching model at those forces, not laboratory readings.
TIE_TABLE_FORCE_KN = (0.0, 10.0, 20.0, 30.0)
TIE_TABLE_ELONGATION_MM = (0.0, 0.15, 0.30, 0.45)

# Two-spring chain: wall, spring k1, node 1, spring k2, node 2.
# Forces are positive to the right. Node 2 is not tied to a second wall.
SPRING_K1_N_PER_M = 100_000.0
SPRING_K2_N_PER_M = 200_000.0
SPRING_F1_N = 500.0
SPRING_F2_N = 300.0

_FAMILY = {
    "N": "force",
    "kN": "force",
    "m": "length",
    "mm": "length",
    "Pa": "stress",
    "MPa": "stress",
    "GPa": "stress",
}
_TO_SI = {
    "N": 1.0,
    "kN": 1000.0,
    "m": 1.0,
    "mm": 0.001,
    "Pa": 1.0,
    "MPa": 1.0e6,
    "GPa": 1.0e9,
}

BAR_FIELDS = (
    "name",
    "material",
    "length_m",
    "width_mm",
    "depth_mm",
    "force_kN",
    "young_GPa",
)
MATERIAL_FIELDS = ("material", "density_kg_m3", "classroom_limit_MPa")


def finite_number(name: str, value: object) -> float:
    """Reject Booleans and non-finite values. A Boolean is not a force."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a finite number")
    number = float(value)
    if not math.isfinite(number):
        raise ValueError(f"{name} must be a finite number")
    return number


def format_number(value: float, digits: int = 3) -> str:
    """Half-up on the positive side, matching js/barbench.js.

    Python's built-in round uses bankers' rounding. This function does not.
    """
    value = finite_number("value", value)
    if not isinstance(digits, int) or isinstance(digits, bool) or digits < 0 or digits > 12:
        raise ValueError("digits must be an integer from 0 to 12")
    scale = 10 ** digits
    scaled = value * scale
    if scaled >= 0:
        rounded = math.floor(scaled + 0.5) / scale
    else:
        rounded = math.ceil(scaled - 0.5) / scale
    if rounded == 0:
        rounded = 0.0
    return f"{rounded:.{digits}f}"


def convert_unit(value: float, from_unit: str, to_unit: str) -> float:
    """Convert within one family. A force cannot become a length."""
    if from_unit not in _TO_SI or to_unit not in _TO_SI:
        raise ValueError(f"unknown unit {from_unit!r} or {to_unit!r}")
    if _FAMILY[from_unit] != _FAMILY[to_unit]:
        raise ValueError(
            f"cannot convert {_FAMILY[from_unit]} ({from_unit}) to {_FAMILY[to_unit]} ({to_unit})"
        )
    si = finite_number("value", value) * _TO_SI[from_unit]
    return si / _TO_SI[to_unit]


def rectangle_area_m2(width_mm: float, depth_mm: float) -> float:
    """Area of a rectangular section. Width and depth are millimetres."""
    width = finite_number("width_mm", width_mm)
    depth = finite_number("depth_mm", depth_mm)
    if width <= 0 or depth <= 0:
        raise ValueError(
            f"width_mm is {width} and depth_mm is {depth}. "
            "A section area must use positive dimensions. The area is not reported as zero."
        )
    return width * depth / 1_000_000.0


def axial_stress_pa(force_n: float, area_m2: float) -> float:
    """Uniform axial stress, force divided by area. Tension is positive."""
    force = finite_number("force_n", force_n)
    area = finite_number("area_m2", area_m2)
    if area <= 0:
        raise ValueError(
            f"area_m2 is {area}. A section area must be positive. "
            "The stress is not reported as zero."
        )
    return force / area


def axial_strain(stress_pa: float, young_pa: float) -> float:
    """Strain under a constant Young's modulus. This is not a nonlinear material law."""
    stress = finite_number("stress_pa", stress_pa)
    young = finite_number("young_pa", young_pa)
    if young <= 0:
        raise ValueError(
            f"young_pa is {young}. Young's modulus must be positive. "
            "The strain is not reported as zero."
        )
    return stress / young


def elongation_m(force_n: float, length_m: float, area_m2: float, young_pa: float) -> float:
    """Change of length, delta = F L / (A E), from stress and strain."""
    length = finite_number("length_m", length_m)
    if length <= 0:
        raise ValueError(
            f"length_m is {length}. Length must be positive. "
            "The elongation is not reported as zero."
        )
    stress = axial_stress_pa(force_n, area_m2)
    return axial_strain(stress, young_pa) * length


def kn_to_n(force_kn: float) -> float:
    return convert_unit(force_kn, "kN", "N")


def gpa_to_pa(young_gpa: float) -> float:
    return convert_unit(young_gpa, "GPa", "Pa")


def pa_to_mpa(stress_pa: float) -> float:
    return convert_unit(stress_pa, "Pa", "MPa")


def m_to_mm(length_m: float) -> float:
    return convert_unit(length_m, "m", "mm")


def mass_kg(area_m2: float, length_m: float, density_kg_m3: float) -> float:
    """Mass of a prismatic bar. Density is kilograms per cubic metre."""
    area = finite_number("area_m2", area_m2)
    length = finite_number("length_m", length_m)
    density = finite_number("density_kg_m3", density_kg_m3)
    if area <= 0 or length <= 0 or density <= 0:
        raise ValueError("area, length, and density must be positive")
    return density * area * length


def vector_add(left: tuple[float, ...], right: tuple[float, ...]) -> tuple[float, ...]:
    """Add two vectors of the same length. Components stay in their given order."""
    if len(left) != len(right) or len(left) == 0:
        raise ValueError("vectors must be the same non-zero length")
    return tuple(finite_number("left", a) + finite_number("right", b) for a, b in zip(left, right))


def dot(left: tuple[float, ...], right: tuple[float, ...]) -> float:
    if len(left) != len(right) or len(left) == 0:
        raise ValueError("vectors must be the same non-zero length")
    total = 0.0
    for a, b in zip(left, right):
        total += finite_number("left", a) * finite_number("right", b)
    return total


def vector_magnitude(components: tuple[float, ...]) -> float:
    if len(components) == 0:
        raise ValueError("a vector needs at least one component")
    return math.sqrt(dot(components, components))


def bar_report(bar: dict) -> dict:
    """Stress, strain, and elongation for one complete bar. Missing numbers raise."""
    for key in BAR_FIELDS:
        if key not in bar or bar[key] is None or bar[key] == "":
            raise ValueError(f"{key} is missing. It is not replaced with zero.")
    name = str(bar["name"]).strip()
    material = str(bar["material"]).strip()
    if not name or not material:
        raise ValueError("name and material must be non-empty text")
    length_m = finite_number("length_m", bar["length_m"])
    width_mm = finite_number("width_mm", bar["width_mm"])
    depth_mm = finite_number("depth_mm", bar["depth_mm"])
    force_kn = finite_number("force_kN", bar["force_kN"])
    young_gpa = finite_number("young_GPa", bar["young_GPa"])
    if length_m <= 0:
        raise ValueError(f"length_m is {length_m}. Length must be positive.")
    area_m2 = rectangle_area_m2(width_mm, depth_mm)
    force_n = kn_to_n(force_kn)
    young_pa = gpa_to_pa(young_gpa)
    stress_pa = axial_stress_pa(force_n, area_m2)
    strain = axial_strain(stress_pa, young_pa)
    change_m = elongation_m(force_n, length_m, area_m2, young_pa)
    return {
        "name": name,
        "material": material,
        "length_m": length_m,
        "width_mm": width_mm,
        "depth_mm": depth_mm,
        "force_kN": force_kn,
        "force_n": force_n,
        "young_GPa": young_gpa,
        "young_pa": young_pa,
        "area_m2": area_m2,
        "area_mm2": width_mm * depth_mm,
        "stress_pa": stress_pa,
        "stress_mpa": pa_to_mpa(stress_pa),
        "strain": strain,
        "elongation_m": change_m,
        "elongation_mm": m_to_mm(change_m),
    }


def stresses_for_load_cases(area_m2: float, forces_kn: tuple[float, ...] | list[float]) -> list[float]:
    """One stress, in MPa, for each force. The loop is the lesson 02 calculation."""
    stresses = []
    for force_kn in forces_kn:
        stress_pa = axial_stress_pa(kn_to_n(force_kn), area_m2)
        stresses.append(pa_to_mpa(stress_pa))
    return stresses


def force_for_elongation_n(change_m: float, length_m: float, area_m2: float, young_pa: float) -> float:
    """Closed form F = delta * A * E / L, rearranged from delta = F L / (A E)."""
    change = finite_number("elongation_m", change_m)
    length = finite_number("length_m", length_m)
    area = finite_number("area_m2", area_m2)
    young = finite_number("young_pa", young_pa)
    if length <= 0 or area <= 0 or young <= 0:
        raise ValueError("length, area, and Young's modulus must be positive")
    return change * area * young / length


def bisection(function, low: float, high: float, tolerance: float = 1e-9, max_iter: int = 80, trace: bool = False):
    """Find a root on an interval that changes sign.

    A step that has not met the tolerance is not returned as a success.
    """
    left = finite_number("low", low)
    right = finite_number("high", high)
    tol = finite_number("tolerance", tolerance)
    if tol <= 0:
        raise ValueError("tolerance must be positive")
    if max_iter < 1:
        raise ValueError("max_iter must be at least 1")
    if left > right:
        left, right = right, left
    f_left = finite_number("function(low)", function(left))
    f_right = finite_number("function(high)", function(right))
    steps = []
    if f_left == 0:
        result = left
        if trace:
            return {"root": result, "steps": steps}
        return result
    if f_right == 0:
        result = right
        if trace:
            return {"root": result, "steps": steps}
        return result
    if f_left * f_right > 0:
        raise ValueError("bisection needs the function to change sign on the interval")
    result = None
    for _ in range(max_iter):
        mid = 0.5 * (left + right)
        f_mid = finite_number("function(mid)", function(mid))
        steps.append({"mid": mid, "residual": f_mid, "width": abs(right - left)})
        if abs(f_mid) <= tol or abs(right - left) <= tol:
            result = mid
            break
        if f_left * f_mid <= 0:
            right = mid
            f_right = f_mid
        else:
            left = mid
            f_left = f_mid
    if result is None:
        raise RuntimeError(
            "bisection did not meet the tolerance. "
            "The last midpoint is not returned as a success."
        )
    if trace:
        return {"root": result, "steps": steps}
    return result


def force_root_n(change_m: float, length_m: float, area_m2: float, young_pa: float) -> dict:
    """Closed form and a bisection root of elongation(force) - target."""
    closed = force_for_elongation_n(change_m, length_m, area_m2, young_pa)

    def residual(force_n: float) -> float:
        return elongation_m(force_n, length_m, area_m2, young_pa) - change_m

    high = max(abs(closed) * 2.0, 1.0)
    found = bisection(residual, 0.0, high, trace=True)
    return {"closed_form_n": closed, "bisection_n": found["root"], "steps": found["steps"]}


def two_spring_chain(k1_n_per_m: float, k2_n_per_m: float, f1_n: float, f2_n: float) -> dict:
    """Displacements of the two-spring chain, from equilibrium.

    The left spring carries both applied forces, so k1 * u1 = f1 + f2.
    The right spring carries f2, so k2 * (u2 - u1) = f2.
    """
    k1 = finite_number("k1_n_per_m", k1_n_per_m)
    k2 = finite_number("k2_n_per_m", k2_n_per_m)
    f1 = finite_number("f1_n", f1_n)
    f2 = finite_number("f2_n", f2_n)
    if k1 <= 0 or k2 <= 0:
        raise ValueError("spring stiffness must be positive. A zero stiffness is not a solved displacement of zero.")
    u1 = (f1 + f2) / k1
    u2 = u1 + f2 / k2
    return {
        "u1_m": u1,
        "u2_m": u2,
        "u1_mm": m_to_mm(u1),
        "u2_mm": m_to_mm(u2),
        "k11": k1 + k2,
        "k12": -k2,
        "k22": k2,
    }


def condition_number_symmetric_2x2(a: float, b: float, c: float) -> float:
    """2-norm condition number of [[a, b], [b, c]] from its eigenvalues."""
    aa = finite_number("a", a)
    bb = finite_number("b", b)
    cc = finite_number("c", c)
    trace = aa + cc
    det = aa * cc - bb * bb
    gap = trace * trace - 4.0 * det
    if gap < 0 and gap > -1e-12:
        gap = 0.0
    if gap < 0:
        raise ValueError("this symmetric matrix produced a negative discriminant")
    root = math.sqrt(gap)
    lam1 = 0.5 * (trace + root)
    lam2 = 0.5 * (trace - root)
    big = max(abs(lam1), abs(lam2))
    small = min(abs(lam1), abs(lam2))
    if small == 0:
        raise ValueError("the matrix is singular. A condition number is not defined for it here.")
    return big / small


def spring_condition_number() -> float:
    chain = two_spring_chain(SPRING_K1_N_PER_M, SPRING_K2_N_PER_M, SPRING_F1_N, SPRING_F2_N)
    return condition_number_symmetric_2x2(chain["k11"], chain["k12"], chain["k22"])


def spring_work_j(stiffness_n_per_m: float, displacement_m: float) -> float:
    """Work of a linear spring, the integral of k x from 0 to u, which is k u^2 / 2."""
    stiffness = finite_number("stiffness_n_per_m", stiffness_n_per_m)
    displacement = finite_number("displacement_m", displacement_m)
    if stiffness <= 0:
        raise ValueError("stiffness must be positive")
    return 0.5 * stiffness * displacement * displacement


def governing_area_m2(
    force_n: float,
    length_m: float,
    young_pa: float,
    stress_limit_pa: float,
    elongation_limit_m: float,
) -> dict:
    """Smallest area that meets both a stress limit and an elongation limit.

    Mass of a prismatic bar grows with area, so the lightest bar sits on the stricter limit.
    """
    force = finite_number("force_n", force_n)
    length = finite_number("length_m", length_m)
    young = finite_number("young_pa", young_pa)
    stress_limit = finite_number("stress_limit_pa", stress_limit_pa)
    elongation_limit = finite_number("elongation_limit_m", elongation_limit_m)
    if force < 0:
        raise ValueError("this teaching limit uses a tensile force")
    if length <= 0 or young <= 0 or stress_limit <= 0 or elongation_limit <= 0:
        raise ValueError("length, modulus, and both limits must be positive")
    area_stress = force / stress_limit
    area_elongation = force * length / (young * elongation_limit)
    if area_elongation >= area_stress:
        chosen = area_elongation
        governed = "elongation"
    else:
        chosen = area_stress
        governed = "stress"
    return {
        "area_m2": chosen,
        "area_mm2": chosen * 1_000_000.0,
        "governed_by": governed,
        "area_stress_m2": area_stress,
        "area_elongation_m2": area_elongation,
    }


def linear_interpolate(xs: tuple[float, ...] | list[float], ys: tuple[float, ...] | list[float], x: float) -> float:
    """Piecewise linear interpolation. Values outside the table raise. They are not extended."""
    if len(xs) != len(ys) or len(xs) < 2:
        raise ValueError("interpolation needs two equal lists of at least two points")
    points = [finite_number("x", item) for item in xs]
    values = [finite_number("y", item) for item in ys]
    for earlier, later in zip(points, points[1:]):
        if later <= earlier:
            raise ValueError("x values must be strictly increasing")
    target = finite_number("x", x)
    if target < points[0] or target > points[-1]:
        raise ValueError("this course does not extrapolate past the table")
    for index, later in enumerate(points):
        if target <= later:
            if index == 0:
                return values[0]
            earlier = points[index - 1]
            span = later - earlier
            weight = (target - earlier) / span
            return values[index - 1] + weight * (values[index] - values[index - 1])
    return values[-1]


def optional_float(text: str, name: str) -> float | None:
    """Blank means absent. Absent is not zero. Other text is an error."""
    if text is None:
        return None
    stripped = str(text).strip()
    if stripped == "":
        return None
    try:
        number = float(stripped)
    except ValueError as error:
        raise ValueError(f"{name} is {stripped!r}, which is not a number. It is not treated as zero.") from error
    if not math.isfinite(number):
        raise ValueError(f"{name} must be a finite number")
    return number


def _read_dicts(path: Path, fields: tuple[str, ...]) -> list[dict]:
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        found = tuple(reader.fieldnames or ())
        if found != fields:
            raise ValueError(f"{path.name} columns are {found}, not {fields}")
        return list(reader)


def read_bars_csv(path: Path | None = None) -> list[dict]:
    """Read the classroom bar table. Empty cells stay missing."""
    raw_rows = _read_dicts(Path(path) if path else DATA_BARS, BAR_FIELDS)
    rows = []
    for index, raw in enumerate(raw_rows, start=2):
        try:
            rows.append(
                {
                    "name": raw["name"].strip(),
                    "material": raw["material"].strip(),
                    "length_m": optional_float(raw["length_m"], "length_m"),
                    "width_mm": optional_float(raw["width_mm"], "width_mm"),
                    "depth_mm": optional_float(raw["depth_mm"], "depth_mm"),
                    "force_kN": optional_float(raw["force_kN"], "force_kN"),
                    "young_GPa": optional_float(raw["young_GPa"], "young_GPa"),
                }
            )
        except ValueError as error:
            raise ValueError(f"row {index} of the bar table: {error}") from error
    return rows


def read_materials_csv(path: Path | None = None) -> list[dict]:
    raw_rows = _read_dicts(Path(path) if path else DATA_MATERIALS, MATERIAL_FIELDS)
    rows = []
    for index, raw in enumerate(raw_rows, start=2):
        try:
            rows.append(
                {
                    "material": raw["material"].strip(),
                    "density_kg_m3": optional_float(raw["density_kg_m3"], "density_kg_m3"),
                    "classroom_limit_MPa": optional_float(raw["classroom_limit_MPa"], "classroom_limit_MPa"),
                }
            )
        except ValueError as error:
            raise ValueError(f"row {index} of the material table: {error}") from error
    return rows


def classify_row(row: dict) -> tuple[str, list[str]]:
    """Split a row into complete, partial, or rejected.

    A negative width is rejected. It is not repaired by taking the absolute value.
    A missing force or modulus leaves the row partial. The missing entry stays missing.
    """
    reasons = []
    for key in ("length_m", "width_mm", "depth_mm"):
        value = row.get(key)
        if value is None:
            reasons.append(f"{key} is missing")
        elif value <= 0:
            reasons.append(f"{key} must be positive, not {value}")
    if not str(row.get("name", "")).strip():
        reasons.append("name is missing")
    if not str(row.get("material", "")).strip():
        reasons.append("material is missing")
    if reasons:
        return "rejected", reasons
    missing = []
    if row.get("force_kN") is None:
        missing.append("force_kN")
    if row.get("young_GPa") is None:
        missing.append("young_GPa")
    if missing:
        return "partial", missing
    return "complete", []


def join_materials(rows: list[dict], materials: list[dict]) -> list[dict]:
    """Attach density and the classroom limit. Do not invent a force or a modulus."""
    by_name = {item["material"]: item for item in materials}
    joined = []
    for row in rows:
        merged = dict(row)
        extra = by_name.get(row.get("material"))
        if extra is None:
            merged["density_kg_m3"] = None
            merged["classroom_limit_MPa"] = None
            merged["material_known"] = False
        else:
            merged["density_kg_m3"] = extra["density_kg_m3"]
            merged["classroom_limit_MPa"] = extra["classroom_limit_MPa"]
            merged["material_known"] = True
        joined.append(merged)
    return joined


def study_rows(rows: list[dict]) -> dict:
    """Calculate what each row can support. Do not fill gaps with zero or with a mean."""
    complete = []
    partial = []
    rejected = []
    for row in rows:
        kind, notes = classify_row(row)
        if kind == "rejected":
            rejected.append({"name": row.get("name"), "reasons": notes})
            continue
        if kind == "partial":
            item = {"name": row.get("name"), "missing": notes, "material": row.get("material")}
            if row.get("force_kN") is not None:
                area = rectangle_area_m2(row["width_mm"], row["depth_mm"])
                item["stress_mpa"] = pa_to_mpa(axial_stress_pa(kn_to_n(row["force_kN"]), area))
            else:
                item["stress_mpa"] = None
            item["elongation_mm"] = None
            partial.append(item)
            continue
        complete.append(bar_report(row))
    return {"complete": complete, "partial": partial, "rejected": rejected}


def mean_stress_by_material(reports: list[dict]) -> dict[str, float]:
    """Mean of the stresses you already accepted. It does not fill a missing row."""
    buckets: dict[str, list[float]] = {}
    for report in reports:
        buckets.setdefault(report["material"], []).append(report["stress_mpa"])
    return {name: sum(values) / len(values) for name, values in buckets.items()}


def worked_tie() -> dict:
    return bar_report(STEEL_TIE)


def write_result_csv(path: Path, reports: list[dict]) -> None:
    """Write complete-bar results. Partial rows are not invented here."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ("name", "material", "force_kN", "area_mm2", "stress_mpa", "strain", "elongation_mm")
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for report in reports:
            writer.writerow({key: report[key] for key in fields})


def write_metadata(path: Path, metadata: dict) -> None:
    """Save a JSON record of what the run was. Import json only when writing."""
    import json

    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
