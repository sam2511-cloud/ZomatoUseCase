"""Filesystem paths resolved from the repository root (Render-safe)."""

from pathlib import Path

# src/runtime_paths.py → repo root is one level up from src/
REPO_ROOT = Path(__file__).resolve().parent.parent


def processed_csv_path() -> Path:
    return REPO_ROOT / "data" / "processed" / "restaurants_cleaned.csv"
