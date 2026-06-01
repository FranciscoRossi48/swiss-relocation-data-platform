# Swiss Relocation Data Platform

![Dashboard preview](docs/dashboard-preview.jpg)

A zero-cost data engineering portfolio project for analyzing Switzerland through public economic, migration and climate indicators.

The project was designed as a personal relocation intelligence platform: it ingests open API-style data, stores raw JSON, builds a local DuckDB warehouse, models analytics-ready tables and exposes the results in a Streamlit dashboard.

## Why Switzerland?

Switzerland is one of my target relocation destinations. Instead of building a generic pipeline, this project uses data engineering to explore the country through indicators that matter for relocation research:

- economy
- migration
- employment
- population
- climate by city

## What This Project Demonstrates

- Multi-source API ingestion patterns
- Raw JSON landing zone design
- Bronze, silver and gold analytical modeling
- Local warehouse development with DuckDB
- SQL transformations
- Data quality testing with pytest
- Streamlit dashboarding
- CI automation with GitHub Actions
- Cost-aware architecture with no paid services

## Data Sources

The project supports live ingestion from:

- World Bank Indicators API for country-level economic and demographic indicators
- Open-Meteo APIs for geocoding and weather/climate data

By default, the pipeline uses checked-in fixtures that mirror the API responses. This keeps tests and CI reproducible without depending on network availability.

## Architecture

```text
World Bank API / fixtures        Open-Meteo API / fixtures
            |                              |
            v                              v
data/raw/world_bank/*.json       data/raw/open_meteo/*.json
            |                              |
            +--------------+---------------+
                           |
                           v
                    DuckDB warehouse
                           |
             +-------------+-------------+
             v                           v
     silver_country_indicators    silver_city_climate
             |                           |
             +-------------+-------------+
                           |
                           v
                gold_relocation_overview
                           |
                           v
                  Streamlit dashboard
```

## Stack

- Python
- Requests
- DuckDB
- Pandas
- Streamlit
- Pytest
- Ruff
- GitHub Actions

No cloud account, API key or paid service is required.

## Quickstart

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
make pipeline
make test
make dashboard
```

Then open:

```text
http://localhost:8501
```

## Live API Ingestion

The default pipeline uses local fixtures:

```bash
make pipeline
```

To refresh raw files from live public APIs:

```bash
make ingest-live
make transform
```

Live ingestion is intentionally separate from CI so the project remains reliable even if an external API is slow or unavailable.

## Commands

```bash
make ingest       # write offline fixture data to raw JSON files
make ingest-live  # fetch live data from public APIs
make transform    # build warehouse tables
make pipeline     # ingest + transform
make dashboard    # run Streamlit locally
make test         # run tests
make lint         # run ruff
make clean        # remove generated raw and warehouse files
```

## Indicators

Country-level indicators:

- GDP per capita
- inflation
- unemployment
- population
- net migration

City-level climate coverage:

- Zurich
- Geneva
- Basel
- Bern
- Lausanne

## Portfolio Story

Suggested short description:

> Built a zero-cost Swiss relocation data platform using Python, public APIs, DuckDB, SQL, Streamlit and GitHub Actions. The project ingests economic, migration and climate indicators, models them into analytics-ready tables, validates data quality and exposes a local dashboard for relocation research.

## Roadmap

- Add official datasets from opendata.swiss.
- Add canton-level salary and cost-of-living indicators if reliable open data is available.
- Add dbt for model documentation and lineage.
- Add a GitHub Pages project write-up with dashboard screenshots.
