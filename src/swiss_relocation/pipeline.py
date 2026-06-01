from __future__ import annotations

import duckdb

from swiss_relocation.config import OPEN_METEO_RAW_DIR, SQL_DIR, WAREHOUSE_PATH, WORLD_BANK_RAW_DIR


def run_sql_file(connection: duckdb.DuckDBPyConnection, file_name: str) -> None:
    connection.execute((SQL_DIR / file_name).read_text())


def run_pipeline() -> None:
    world_bank_files = sorted(WORLD_BANK_RAW_DIR.glob("*.json"))
    climate_files = sorted(OPEN_METEO_RAW_DIR.glob("*.json"))
    if not world_bank_files or not climate_files:
        raise FileNotFoundError("Missing raw data. Run `make ingest` first.")

    WAREHOUSE_PATH.parent.mkdir(parents=True, exist_ok=True)
    with duckdb.connect(str(WAREHOUSE_PATH)) as connection:
        connection.execute("create or replace table bronze_world_bank(filename varchar, payload json)")
        connection.execute("create or replace table bronze_city_climate(filename varchar, payload json)")

        for path in world_bank_files:
            connection.execute(
                "insert into bronze_world_bank values (?, ?::json)",
                [str(path), path.read_text()],
            )

        for path in climate_files:
            connection.execute(
                "insert into bronze_city_climate values (?, ?::json)",
                [str(path), path.read_text()],
            )

        run_sql_file(connection, "silver_country_indicators.sql")
        run_sql_file(connection, "silver_city_climate.sql")
        run_sql_file(connection, "gold_relocation_overview.sql")

    print(f"Built warehouse at {WAREHOUSE_PATH}")


if __name__ == "__main__":
    run_pipeline()
