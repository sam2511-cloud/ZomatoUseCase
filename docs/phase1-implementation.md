# Phase 1 Implementation Guide

This guide documents the implemented **Phase 1: Foundation and Data Layer**.

## What is implemented

- Dataset ingestion from Hugging Face dataset id:
  - `ManikaSaini/zomato-restaurant-recommendation`
- Optional ingestion from a local CSV file (for offline runs)
- Data cleaning and normalization:
  - required field validation (`restaurant_name`, `location`)
  - location normalization with city synonym handling
  - cuisine parsing and token normalization
  - numeric extraction/validation for rating and cost
- Feature extraction and standardization:
  - normalized restaurant name
  - canonical location + raw location
  - normalized cuisine tokens
  - stable restaurant id
  - source row hash for traceability
- Deduplication using normalized identity signature
- Processed dataset export for downstream phases

## Files added

- `src/zomato_pipeline/config.py`
- `src/zomato_pipeline/phase1.py`
- `src/zomato_pipeline/__init__.py`
- `run_phase1.py`
- `requirements.txt`

## Output artifacts

- Raw export: `data/raw/zomato_raw.csv`
- Processed export: `data/processed/restaurants_cleaned.csv`

## How to run

1. Install dependencies:
   - `pip install -r requirements.txt`
2. Run with Hugging Face source:
   - `python run_phase1.py`
3. Run with local CSV source:
   - `python run_phase1.py --input-csv "path/to/zomato.csv"`

## CLI options

- `--dataset-id` (default: `ManikaSaini/zomato-restaurant-recommendation`)
- `--split` (default: `train`)
- `--input-csv` (optional local dataset path)
- `--data-dir` (default: `data`)

