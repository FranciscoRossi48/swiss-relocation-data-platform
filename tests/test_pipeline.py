import duckdb

from swiss_relocation.config import WAREHOUSE_PATH
from swiss_relocation.ingest import ingest
from swiss_relocation.pipeline import run_pipeline


def setup_module() -> None:
    ingest(use_live_apis=False)
    run_pipeline()


def test_expected_tables_exist() -> None:
    with duckdb.connect(str(WAREHOUSE_PATH), read_only=True) as connection:
        tables = {row[0] for row in connection.execute("show tables").fetchall()}

    assert {
        "bronze_world_bank",
        "bronze_city_climate",
        "silver_country_indicators",
        "silver_city_climate",
        "gold_relocation_overview",
    } <= tables


def test_gold_overview_has_required_metrics() -> None:
    with duckdb.connect(str(WAREHOUSE_PATH), read_only=True) as connection:
        invalid_count = connection.execute(
            """
            select count(*)
            from gold_relocation_overview
            where gdp_per_capita_usd is null
               or inflation_annual_pct is null
               or unemployment_pct is null
               or population is null
               or net_migration is null
            """
        ).fetchone()[0]

    assert invalid_count == 0


def test_country_indicator_years_are_unique() -> None:
    with duckdb.connect(str(WAREHOUSE_PATH), read_only=True) as connection:
        duplicate_count = connection.execute(
            """
            select count(*)
            from (
                select indicator_code, year
                from silver_country_indicators
                group by indicator_code, year
                having count(*) > 1
            )
            """
        ).fetchone()[0]

    assert duplicate_count == 0


def test_city_climate_values_are_valid() -> None:
    with duckdb.connect(str(WAREHOUSE_PATH), read_only=True) as connection:
        invalid_count = connection.execute(
            """
            select count(*)
            from silver_city_climate
            where avg_temperature_c is null
               or annual_precipitation_mm <= 0
               or rainy_days <= 0
            """
        ).fetchone()[0]
        city_count = connection.execute("select count(*) from silver_city_climate").fetchone()[0]

    assert invalid_count == 0
    assert city_count >= 5

