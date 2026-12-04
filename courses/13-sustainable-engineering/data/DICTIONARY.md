# Data dictionary

Teaching factors live in data/factors.csv after project/run_project.py. Each row has factor_id, material, value, unit, synthetic, indicator, modules, boundary, geography, technology, year, source, declared_unit, and conversion.

Research quotes live in data/research_quotes.json. used_in_capstone is false for every row.

Snapshot keys in project/results.json are the deterministic comparison. The monte_carlo object is a seeded NumPy draw and is not reproduced by the browser.

Units: kg, m3, kgCO2e, kgCO2e/kg, kgCO2e/m3, kgCO2e per kg-km. A per-tonne factor is divided by 1000 before it multiplies a kilogram.
