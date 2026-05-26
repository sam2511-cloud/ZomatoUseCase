"""Configuration and constants for the Phase 1 pipeline."""

from dataclasses import dataclass
from pathlib import Path


CITY_SYNONYMS = {
    "b'lore": "bengaluru",
    "bangalore": "bengaluru",
    "blr": "bengaluru",
    "bombay": "mumbai",
    "new delhi": "delhi",
}


CUISINE_SPLIT_TOKENS = [",", "/", "|", ";", "&"]


DEFAULT_REQUIRED_COLUMNS = [
    "restaurant_name",
    "location",
]


DEFAULT_OUTPUT_COLUMNS = [
    "restaurant_id",
    "restaurant_name",
    "restaurant_name_normalized",
    "location_raw",
    "location",
    "cuisines",
    "cuisine_tokens",
    "cost_for_two",
    "rating",
    "source_row_hash",
]


@dataclass(frozen=True)
class Phase1Paths:
    """Filesystem locations used by the phase 1 data pipeline."""

    raw_dir: Path
    processed_dir: Path
    raw_export_file: str = "zomato_raw.csv"
    processed_export_file: str = "restaurants_cleaned.csv"

    @property
    def raw_export_path(self) -> Path:
        return self.raw_dir / self.raw_export_file

    @property
    def processed_export_path(self) -> Path:
        return self.processed_dir / self.processed_export_file

