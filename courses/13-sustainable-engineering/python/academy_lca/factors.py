"""Emission factors with provenance. A synthetic factor is not an industry average."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from academy_lca.errors import FactorError


@dataclass(frozen=True)
class Factor:
    factor_id: str
    material: str
    value: float
    unit: str
    synthetic: bool
    indicator: str
    modules: str
    boundary: str
    geography: str
    technology: str
    year: str
    source: str
    declared_unit: str
    conversion: str

    def require_synthetic_label(self) -> None:
        if self.synthetic and "synthetic" not in self.source.lower():
            raise FactorError(f"{self.factor_id} is synthetic but the source text does not say so")
        if not self.synthetic and "synthetic" in self.source.lower():
            raise FactorError(f"{self.factor_id} is marked real but the source says synthetic")


def teaching_factors() -> dict[str, Factor]:
    """Round teaching factors. They are not EPDs and not GB/T 51366 values."""
    rows = [
        Factor(
            "SYN-STEEL-A1A3",
            "teaching solid-web steel section",
            2.0,
            "kgCO2e/kg",
            True,
            "GWP, teaching fossil indicator, not EN 15804 GWP-total",
            "A1-A3",
            "cradle-to-gate product stage only",
            "unspecified teaching geography",
            "unspecified",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg of steel",
            "none",
        ),
        Factor(
            "SYN-BAR-A1A3",
            "teaching reinforcing bar",
            1.5,
            "kgCO2e/kg",
            True,
            "GWP, teaching fossil indicator, not EN 15804 GWP-total",
            "A1-A3",
            "cradle-to-gate product stage only",
            "unspecified teaching geography",
            "unspecified",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg of bar",
            "none",
        ),
        Factor(
            "SYN-CONC-A1A3",
            "teaching concrete",
            350.0,
            "kgCO2e/m3",
            True,
            "GWP, teaching fossil indicator, not EN 15804 GWP-total",
            "A1-A3",
            "cradle-to-gate product stage only",
            "unspecified teaching geography",
            "unspecified grade",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 m3 of concrete",
            "none",
        ),
        Factor(
            "SYN-TRANSPORT",
            "teaching road transport",
            0.00012,
            "kgCO2e/(kg*km)",
            True,
            "GWP, teaching fossil indicator",
            "A4",
            "transport of the product to a teaching site",
            "unspecified",
            "unspecified vehicle and load factor",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg carried 1 km",
            "0.00012 kgCO2e/(kg*km) = 120 gCO2e per tonne-kilometre",
        ),
        Factor(
            "SYN-COATING",
            "teaching protective coating",
            4.0,
            "kgCO2e/kg",
            True,
            "GWP, teaching fossil indicator",
            "A1-A3 of a replaced coating, counted in B4",
            "product stage of the coating only",
            "unspecified",
            "unspecified",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg of coating",
            "none",
        ),
        Factor(
            "SYN-EOL",
            "teaching end-of-life processing",
            0.02,
            "kgCO2e/kg",
            True,
            "GWP, teaching fossil indicator",
            "C",
            "a single end-of-life process, not a split of C1 to C4",
            "unspecified",
            "unspecified",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg processed",
            "none",
        ),
        Factor(
            "SYN-D-STEEL",
            "teaching steel benefit beyond the boundary",
            -0.4,
            "kgCO2e/kg",
            True,
            "GWP, teaching fossil indicator",
            "D",
            "beyond the system boundary, not part of A to C",
            "unspecified",
            "unspecified recovery route",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg of steel",
            "none",
        ),
        Factor(
            "SYN-D-BAR",
            "teaching bar benefit beyond the boundary",
            -0.2,
            "kgCO2e/kg",
            True,
            "GWP, teaching fossil indicator",
            "D",
            "beyond the system boundary, not part of A to C",
            "unspecified",
            "unspecified recovery route",
            "not an EPD year",
            "synthetic teaching factor, not an industry average and not an EPD",
            "1 kg of bar",
            "none",
        ),
    ]
    found = {row.factor_id: row for row in rows}
    for row in found.values():
        row.require_synthetic_label()
    return found


def research_quotes() -> list[dict[str, object]]:
    """Numbers read from research files. They are not reused as capstone factors.

    ShellBench states that the GB/T rows were checked against a third-party copy
    because the official site did not resolve. This course did not open that PDF.
    The diagrid module assigns 1.55 with no EPD citation in the lines that were read.
    """
    return [
        {
            "repo": "ShellBench",
            "commit": "e3a724f69782",
            "file": "data/carbon_factors.csv",
            "material": "C30",
            "value": 295.0,
            "unit": "kgCO2e/m3",
            "modules": "as recorded for the ShellBench A1-A3 screening count, not a whole-life total",
            "source": "GB/T 51366-2019 Appendix D row cited in that CSV; third-party copy, official PDF not opened here",
            "synthetic": False,
            "used_in_capstone": False,
        },
        {
            "repo": "ShellBench",
            "commit": "e3a724f69782",
            "file": "data/carbon_factors.csv",
            "material": "C40",
            "value": 340.0,
            "unit": "kgCO2e/m3",
            "modules": "interpolated in that CSV from C30 295 and C50 385; not a table row",
            "source": "GB/T 51366-2019 Appendix D as cited in the CSV; linear interpolation by the study, not an EPD",
            "synthetic": False,
            "used_in_capstone": False,
        },
        {
            "repo": "ShellBench",
            "commit": "e3a724f69782",
            "file": "data/carbon_factors.csv",
            "material": "HRB400",
            "value": 2340.0,
            "unit": "kgCO2e/t",
            "modules": "as recorded for the ShellBench A1-A3 screening count",
            "source": "GB/T 51366-2019 Appendix D hot-rolled carbon steel bar, as cited in the CSV",
            "synthetic": False,
            "used_in_capstone": False,
        },
        {
            "repo": "diagrid-seismic-opt",
            "commit": "1f648409c1c8",
            "file": "src/diagrid_opt/carbon_lca.py",
            "material": "STEEL_FACTOR",
            "value": 1.55,
            "unit": "kgCO2e/kg",
            "modules": "the function docstring says A1-A3 and a specified single-event repair",
            "source": "assigned in that file; the lines read do not name an EPD",
            "synthetic": False,
            "used_in_capstone": False,
        },
        {
            "repo": "diagrid-seismic-opt",
            "commit": "1f648409c1c8",
            "file": "src/diagrid_opt/carbon_lca.py",
            "material": "GLULAM_FOSSIL_FACTOR",
            "value": 0.512,
            "unit": "kgCO2e/kg",
            "modules": "fossil term in that module; biogenic is a separate assigned value -0.98",
            "source": "assigned in that file; the lines read do not name an EPD",
            "synthetic": False,
            "used_in_capstone": False,
        },
        {
            "repo": "diagrid-seismic-opt",
            "commit": "1f648409c1c8",
            "file": "src/diagrid_opt/carbon_lca.py",
            "material": "NITI_FACTOR",
            "value": 28.0,
            "unit": "kgCO2e/kg",
            "modules": "assigned next to the steel factor; not a whole-life fuse LCA by itself",
            "source": "assigned in that file; the lines read do not name an EPD",
            "synthetic": False,
            "used_in_capstone": False,
        },
        {
            "repo": "P2_ribs_vs_thickness",
            "commit": "d2f850ea59ec",
            "file": "report/report.md",
            "material": "in-situ C32/40 with 25 percent GGBS, reinforcement excluded",
            "value": 0.120,
            "unit": "kgCO2e/kg",
            "modules": "the report says A1-A3 only, so equal volume is equal carbon in that study",
            "source": "report names IStructE (2022), How to calculate embodied carbon, 2nd ed., Table 2.3, ICE database (2020); the book was not opened here; the report asks the author to confirm",
            "synthetic": False,
            "used_in_capstone": False,
        },
    ]


def as_records(table: dict[str, Factor]) -> list[dict[str, object]]:
    return [asdict(row) for row in table.values()]
