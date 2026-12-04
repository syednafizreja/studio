"""Write the capstone tables, plots, and report from the teaching calculation."""

from __future__ import annotations

import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats

from academy_lca.classroom import reference_pair, snapshot
from academy_lca.factors import as_records, research_quotes, teaching_factors
from academy_lca.monte_carlo import correlated_steel_and_bar, quantiles, sample_factor
from academy_lca.scenarios import MC_DRAWS, MC_RHO, MC_SEED, MC_SIGMA

ROOT = Path(__file__).resolve().parents[2]
INK = "#0d0d0e"
CYAN = "#22d3ee"
SAND = "#c6b59a"
GREY = "#9aa3ab"


def monte_carlo_block(values: dict[str, float]) -> dict[str, object]:
    """Correlated steel and bar shocks. Concrete is a separate draw, not added in."""
    coupled = correlated_steel_and_bar(
        MC_SEED, MC_DRAWS, values["steel_mass_kg"], values["rc_bar_kg"], MC_RHO, MC_SIGMA
    )
    independent = correlated_steel_and_bar(
        MC_SEED, MC_DRAWS, values["steel_mass_kg"], values["rc_bar_kg"], 0.0, MC_SIGMA
    )
    concrete = sample_factor(MC_SEED, MC_DRAWS, 350.0, MC_SIGMA) * values["rc_volume_m3"]
    analytical = {
        "indicator": "lognormal median 2.0 kgCO2e/kg, sigma 0.15, not the member total",
        "p05": float(stats.lognorm.ppf(0.05, s=MC_SIGMA, scale=2.0)),
        "p50": float(stats.lognorm.ppf(0.50, s=MC_SIGMA, scale=2.0)),
        "p95": float(stats.lognorm.ppf(0.95, s=MC_SIGMA, scale=2.0)),
    }
    return {
        "seed": MC_SEED,
        "draws": MC_DRAWS,
        "sigma": MC_SIGMA,
        "rho_assumption": MC_RHO,
        "steel_and_bar_correlated": coupled,
        "steel_and_bar_rho0": independent,
        "concrete_a1a3_independent": quantiles(concrete),
        "concrete_is_separate": True,
        "analytical_steel_factor": analytical,
        "note": "rho is assumed. The concrete draw is not mixed into the correlated total.",
    }


def results_payload() -> dict[str, object]:
    values = snapshot()
    steel, concrete = reference_pair()
    return {
        "functional_unit": (
            "one simply supported member, span 6 m, live load 20 kN/m plus self-weight, "
            "classroom stress and deflection checks, reference study period 50 years"
        ),
        "boundary": "A1-A3, A4, A5 waste allowance, B4 coating replacement for steel, and one C term. Module D is beside that sum.",
        "factors": "synthetic teaching factors only",
        "snapshot": values,
        "steel_modules": {key: steel[key] for key in ("A1A3", "A4", "A5", "B4", "C", "D", "a_to_c_kgco2e")},
        "rc_modules": {key: concrete[key] for key in ("A1A3", "A4", "A5", "B4", "C", "D", "a_to_c_kgco2e")},
        "monte_carlo": monte_carlo_block(values),
        "not_a_building_lca": True,
        "not_a_universal_ranking": True,
    }


def write_tables() -> None:
    data = ROOT / "data"
    data.mkdir(exist_ok=True)
    frame = pd.DataFrame(as_records(teaching_factors()))
    frame.to_csv(data / "factors.csv", index=False)
    frame.to_json(data / "factors.json", orient="records", indent=2)
    (data / "research_quotes.json").write_text(json.dumps(research_quotes(), indent=2), encoding="utf-8")
    project = ROOT / "project"
    project.mkdir(exist_ok=True)
    payload = results_payload()
    (project / "results.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    _plots(payload["snapshot"], project)
    _report(payload, project)


def _plots(values: dict[str, float], project: Path) -> None:
    labels = ["A1-A3", "A4", "A5", "B4", "C"]
    steel = [values["steel_a1a3"], values["steel_a4"], values["steel_a5"], values["steel_b4"], values["steel_c"]]
    rc = [values["rc_a1a3"], values["rc_a4"], values["rc_a5"], values["rc_b4"], values["rc_c"]]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    pos = list(range(len(labels)))
    ax.bar([p - 0.18 for p in pos], steel, width=0.36, color=CYAN, edgecolor=INK, label="Steel member")
    ax.bar([p + 0.18 for p in pos], rc, width=0.36, color=GREY, edgecolor=INK, label="Reinforced concrete")
    ax.scatter([5], [values["steel_d"]], color=SAND, edgecolor=INK, s=40, zorder=3, label="Module D, not in the sum")
    ax.scatter([5.4], [values["rc_d"]], color=SAND, edgecolor=INK, s=40, zorder=3)
    ax.axhline(0, color=INK, linewidth=0.6)
    ax.set_xticks(pos + [5.2])
    ax.set_xticklabels(labels + ["D"])
    ax.set_ylabel("kgCO2e")
    ax.set_title("Teaching modules. D is plotted and not added.")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(project / "modules.png", dpi=140)
    plt.close(fig)

    factors = [1.0, 1.5, 2.0, values["break_even_steel_factor"], 3.2]
    mass_scale = values["steel_a1a3"] / values["steel_per_kg"] * (1 + 0.02)
    other = values["steel_a_to_c"] - values["steel_a1a3"] * (1 + 0.02)
    series = [other + mass_scale * factor for factor in factors]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(factors, series, color=CYAN, marker="o", markerfacecolor="white", markeredgecolor=INK)
    ax.axhline(values["rc_a_to_c"], color=GREY, label="RC A-to-C at 80 km")
    ax.axvline(values["break_even_steel_factor"], color=SAND, label="Steel factor that matches")
    ax.set_xlabel("Synthetic steel A1-A3 factor, kgCO2e/kg")
    ax.set_ylabel("Steel A-to-C, kgCO2e")
    ax.set_title("Where the teaching ranking changes")
    ax.legend(frameon=False)
    fig.tight_layout()
    fig.savefig(project / "sensitivity.png", dpi=140)
    plt.close(fig)


def _report(payload: dict[str, object], project: Path) -> None:
    values = payload["snapshot"]
    coupled = payload["monte_carlo"]["steel_and_bar_correlated"]
    text = f"""# Teaching comparison of two classroom members

The functional unit is one simply supported member spanning 6 m, carrying 20 kN/m live load plus self-weight, checked against classroom stress and deflection limits, over a 50 year study period.

The factors are synthetic. They are not EPDs, not GB/T 51366 values, and not industry averages. This comparison is not a market claim about steel and concrete. It is not a building life-cycle assessment.

## What is inside the sum

Included: A1-A3, A4 at 80 km, an A5 waste allowance, B4 for one coating replacement on the steel member, and one lumped C term. Module D is reported beside the sum. Concrete has no Module D factor in this set, so none is invented.

Steel A-to-C is {values["steel_a_to_c"]:.3f} kgCO2e. Reinforced concrete A-to-C is {values["rc_a_to_c"]:.3f} kgCO2e. Both members pass the classroom checks. A lighter steel section at area 0.002 m2 and second moment 4e-5 m4 has lower carbon and fails the stress and deflection checks. It is not the selected design.

Folding Module D would give {values["steel_if_d_folded"]:.3f} kgCO2e for steel and {values["rc_if_d_folded"]:.3f} kgCO2e for concrete. Those numbers are stored so they are not mistaken for the result.

## What is robust here

Under these factors, both at 80 km and at 800 km, the feasible steel member has the lower A-to-C. Per kilogram, the synthetic concrete factor is lower than the synthetic steel factor. That ranking is the reverse of the member ranking. A per-kilogram comparison does not answer the functional unit.

The steel factor that would match the concrete member at 80 km is {values["break_even_steel_factor"]:.3f} kgCO2e/kg. The teaching value is 2.0. The ranking depends on that gap.

## What is not robust

Transport does not reverse this pair, because the concrete member is heavier. A different waste rule, a real EPD, a fire-protection mass, a connection mass, or an operational-energy term could. Module D is a synthetic credit and must not be subtracted to create the reported result.

The correlated steel-and-bar draw, seed {payload["monte_carlo"]["seed"]}, {payload["monte_carlo"]["draws"]} draws, rho {payload["monte_carlo"]["rho_assumption"]}, has a 5 to 95 percent interval from {coupled["p05"]:.3f} to {coupled["p95"]:.3f} kgCO2e. That interval is the steel mass times the steel factor plus the bar mass times the bar factor. It is not the member A-to-C total. Concrete is not inside that interval. The browser laboratory uses a different generator and does not claim these quantiles.

No product EPD was opened. Research inventories were read and were not copied into this ranking.
"""
    (project / "REPORT.md").write_text(text, encoding="utf-8")
