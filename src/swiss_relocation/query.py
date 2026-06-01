import duckdb

from swiss_relocation.config import WAREHOUSE_PATH


def main() -> None:
    with duckdb.connect(str(WAREHOUSE_PATH), read_only=True) as connection:
        print("Relocation overview")
        print(connection.sql("select * from gold_relocation_overview order by year").df())
        print("\nCity climate")
        print(connection.sql("select * from silver_city_climate order by city").df())


if __name__ == "__main__":
    main()

