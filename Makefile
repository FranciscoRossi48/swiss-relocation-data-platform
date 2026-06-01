.PHONY: ingest ingest-live transform pipeline dashboard test lint clean

ingest:
	python -m swiss_relocation.ingest

ingest-live:
	python -m swiss_relocation.ingest --live

transform:
	python -m swiss_relocation.pipeline

pipeline: ingest transform

dashboard:
	streamlit run src/swiss_relocation/dashboard.py

test:
	pytest

lint:
	ruff check .

clean:
	rm -f data/raw/world_bank/*.json data/raw/open_meteo/*.json data/warehouse.duckdb

