# World Bank Population ETL Pipeline

## Project Overview

This project builds a Python-based ETL pipeline
to extract population data from the World Bank API.

The pipeline collects annual population data for:

- United Kingdom (GBR)
- France (FRA)
- Germany (DEU)

Time range: 2000–2024.

The pipeline extracts API data, validates and transforms
records using Pandas, and stores the processed data
in Parquet format.

## Project Structure

world_bank_prac/
├── src/
│   └── de_learning/
│       ├── config.py
│       ├── api_client.py
│       ├── extract.py
│       ├── transform.py
│       └── storage.py
├── data/
│   ├── raw/
│   └── processed/
├── tests/
│   └── test_transform.py
├── world_bank_text.py
├── duckdb_practice.py
└── pyproject.toml

## ETL Process

1. **Extract** – Retrieve population data from the World Bank API.
2. **Validate** – Check API responses and handle request failures.
3. **Transform** – Clean data, remove duplicates, and validate records using Pandas.
4. **Store** – Save raw data as JSON and processed data as Parquet.
5. **Query** – Use DuckDB to query the processed Parquet file.

## Requirements

- Python 3.14
- Pandas
- Requests
- PyArrow
- DuckDB

Install dependencies:

pip install -e .

## Run the Pipeline

Run the following command from the project root:

python world_bank_text.py

## Output

- `data/raw/population_raw.json` – Original data retrieved from the API.
- `data/processed/population_data.parquet` – Cleaned and validated data.

The pipeline currently produces 75 records:
25 records per country across 2000–2024.

## Data Quality

The pipeline performs the following checks:

- Removes duplicate records.
- Detects conflicting business keys.
- Rejects negative population values.
- Validates the year range (2000–2024).
- Handles missing population values.