from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"
WORLD_BANK_RAW_DIR = RAW_DIR / "world_bank"
OPEN_METEO_RAW_DIR = RAW_DIR / "open_meteo"
WAREHOUSE_PATH = DATA_DIR / "warehouse.duckdb"
SQL_DIR = PROJECT_ROOT / "sql"

COUNTRY_CODE = "CHE"
START_YEAR = 2014
END_YEAR = 2024

WORLD_BANK_INDICATORS = {
    "NY.GDP.PCAP.CD": "gdp_per_capita_usd",
    "FP.CPI.TOTL.ZG": "inflation_annual_pct",
    "SL.UEM.TOTL.ZS": "unemployment_pct",
    "SP.POP.TOTL": "population",
    "SM.POP.NETM": "net_migration",
}

SWISS_CITIES = {
    "Zurich": {"latitude": 47.3769, "longitude": 8.5417},
    "Geneva": {"latitude": 46.2044, "longitude": 6.1432},
    "Basel": {"latitude": 47.5596, "longitude": 7.5886},
    "Bern": {"latitude": 46.948, "longitude": 7.4474},
    "Lausanne": {"latitude": 46.5197, "longitude": 6.6323},
}

