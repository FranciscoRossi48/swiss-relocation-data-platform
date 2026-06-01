from __future__ import annotations

from swiss_relocation.config import SWISS_CITIES, WORLD_BANK_INDICATORS


YEARS = list(range(2014, 2025))

SERIES = {
    "gdp_per_capita_usd": [85833, 82082, 80172, 80449, 85335, 84121, 87100, 93457, 92102, 99995, 104000],
    "inflation_annual_pct": [-0.01, -1.14, -0.43, 0.53, 0.94, 0.36, -0.73, 0.58, 2.84, 2.14, 1.25],
    "unemployment_pct": [4.83, 4.80, 4.92, 4.80, 4.71, 4.39, 4.82, 5.06, 4.29, 4.05, 4.20],
    "population": [
        8188649,
        8282396,
        8373338,
        8451840,
        8514329,
        8575280,
        8636561,
        8703405,
        8775760,
        8848698,
        8950000,
    ],
    "net_migration": [75000, 72000, 65000, 53000, 51000, 48000, 55000, 61000, 68000, 98000, 85000],
}

CITY_CLIMATE = {
    "Zurich": {"avg_temperature_c": 10.7, "annual_precipitation_mm": 1134, "rainy_days": 137},
    "Geneva": {"avg_temperature_c": 11.6, "annual_precipitation_mm": 1005, "rainy_days": 121},
    "Basel": {"avg_temperature_c": 11.3, "annual_precipitation_mm": 842, "rainy_days": 124},
    "Bern": {"avg_temperature_c": 9.8, "annual_precipitation_mm": 1059, "rainy_days": 132},
    "Lausanne": {"avg_temperature_c": 11.2, "annual_precipitation_mm": 1080, "rainy_days": 128},
}


def world_bank_payload(indicator_code: str) -> list[dict]:
    indicator_name = WORLD_BANK_INDICATORS[indicator_code]
    rows = []
    for year, value in zip(YEARS, SERIES[indicator_name], strict=True):
        rows.append(
            {
                "indicator": {"id": indicator_code, "value": indicator_name},
                "country": {"id": "CH", "value": "Switzerland"},
                "countryiso3code": "CHE",
                "date": str(year),
                "value": value,
                "unit": "",
                "obs_status": "",
                "decimal": 1,
            }
        )
    return [{"page": 1, "pages": 1, "per_page": 200, "total": len(rows)}, rows]


def climate_payload(city: str) -> dict:
    coordinates = SWISS_CITIES[city]
    climate = CITY_CLIMATE[city]
    return {
        "city": city,
        "latitude": coordinates["latitude"],
        "longitude": coordinates["longitude"],
        "source": "offline_fixture",
        "annual": climate,
    }

