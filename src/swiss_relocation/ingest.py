from __future__ import annotations

import argparse
import json
from datetime import date, timedelta
from pathlib import Path
from typing import Any

import requests

from swiss_relocation.config import (
    COUNTRY_CODE,
    END_YEAR,
    OPEN_METEO_RAW_DIR,
    START_YEAR,
    SWISS_CITIES,
    WORLD_BANK_INDICATORS,
    WORLD_BANK_RAW_DIR,
)
from swiss_relocation.fixtures import climate_payload, world_bank_payload


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True))


def fetch_world_bank_indicator(indicator_code: str) -> list[dict]:
    url = f"https://api.worldbank.org/v2/country/{COUNTRY_CODE}/indicator/{indicator_code}"
    response = requests.get(
        url,
        params={"format": "json", "per_page": 200, "date": f"{START_YEAR}:{END_YEAR}"},
        timeout=30,
    )
    response.raise_for_status()
    return response.json()


def fetch_open_meteo_city(city: str, latitude: float, longitude: float) -> dict:
    end = date.today() - timedelta(days=7)
    start = end - timedelta(days=365)
    response = requests.get(
        "https://archive-api.open-meteo.com/v1/archive",
        params={
            "latitude": latitude,
            "longitude": longitude,
            "start_date": start.isoformat(),
            "end_date": end.isoformat(),
            "daily": "temperature_2m_mean,precipitation_sum,rain_sum",
            "timezone": "Europe/Zurich",
        },
        timeout=30,
    )
    response.raise_for_status()
    payload = response.json()
    daily = payload["daily"]
    temperatures = [value for value in daily["temperature_2m_mean"] if value is not None]
    precipitation = [value or 0 for value in daily["precipitation_sum"]]
    rainy_days = sum(1 for value in precipitation if value > 0)
    return {
        "city": city,
        "latitude": latitude,
        "longitude": longitude,
        "source": "open_meteo_archive_api",
        "annual": {
            "avg_temperature_c": round(sum(temperatures) / len(temperatures), 2),
            "annual_precipitation_mm": round(sum(precipitation), 2),
            "rainy_days": rainy_days,
        },
    }


def ingest(use_live_apis: bool = False) -> None:
    for indicator_code in WORLD_BANK_INDICATORS:
        payload = (
            fetch_world_bank_indicator(indicator_code)
            if use_live_apis
            else world_bank_payload(indicator_code)
        )
        write_json(WORLD_BANK_RAW_DIR / f"{indicator_code}.json", payload)

    for city, coordinates in SWISS_CITIES.items():
        payload = (
            fetch_open_meteo_city(city, coordinates["latitude"], coordinates["longitude"])
            if use_live_apis
            else climate_payload(city)
        )
        write_json(OPEN_METEO_RAW_DIR / f"{city.lower()}.json", payload)

    mode = "live APIs" if use_live_apis else "offline fixtures"
    print(f"Wrote raw Swiss relocation data using {mode}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--live", action="store_true", help="Fetch data from live public APIs.")
    args = parser.parse_args()
    ingest(use_live_apis=args.live)


if __name__ == "__main__":
    main()

