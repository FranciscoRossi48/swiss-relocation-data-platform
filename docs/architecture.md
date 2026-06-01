# Architecture

## Goal

Build a cost-free, local data platform for Swiss relocation research using public API patterns and reproducible offline fixtures.

## Design Choices

- Raw files are stored as JSON to mirror API landing zones.
- DuckDB acts as a local analytical warehouse.
- SQL owns the transformation layer.
- Streamlit exposes a lightweight dashboard.
- CI uses offline fixtures to avoid flaky external API dependencies.

## Layers

- `bronze_world_bank`: raw World Bank API payloads.
- `bronze_city_climate`: raw Open-Meteo-style city climate payloads.
- `silver_country_indicators`: normalized country indicator rows.
- `silver_city_climate`: normalized city climate profiles.
- `gold_relocation_overview`: one row per year with relocation-relevant indicators.

