"""Phase 1 implementation: data ingestion and preparation."""

from __future__ import annotations

import argparse
import hashlib
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import pandas as pd

from .config import (
    CITY_SYNONYMS,
    CUISINE_SPLIT_TOKENS,
    DEFAULT_OUTPUT_COLUMNS,
    DEFAULT_REQUIRED_COLUMNS,
    Phase1Paths,
)


def _normalize_spaces(value: Any) -> str:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def _normalize_location(value: str) -> str:
    normalized = _normalize_spaces(value).lower()
    return CITY_SYNONYMS.get(normalized, normalized)


def _extract_numeric(value: Any) -> float | None:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return None

    raw = str(value)
    cleaned = re.sub(r"[^0-9.]", "", raw)
    if not cleaned:
        return None

    try:
        return float(cleaned)
    except ValueError:
        return None


def _split_cuisines(value: Any) -> list[str]:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return []

    text = str(value)
    for token in CUISINE_SPLIT_TOKENS:
        text = text.replace(token, ",")

    cuisines = []
    for part in text.split(","):
        normalized = _normalize_spaces(part).lower()
        if normalized:
            cuisines.append(normalized)
    return sorted(set(cuisines))


def _hash_row(values: list[str]) -> str:
    serialized = "|".join(values)
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()[:16]


def _build_restaurant_id(name: str, location: str, cuisines: list[str]) -> str:
    key = f"{name}|{location}|{','.join(cuisines)}"
    return f"rst_{hashlib.md5(key.encode('utf-8')).hexdigest()[:12]}"


def _rename_known_columns(df: pd.DataFrame) -> pd.DataFrame:
    mapping = {}
    normalized_to_original = {col.strip().lower(): col for col in df.columns}

    candidates = {
        "restaurant_name": ["restaurant name", "name", "res_name", "restaurant"],
        "location": ["location", "city", "area", "address"],
        "cuisines": ["cuisines", "cuisine", "food_type"],
        "cost_for_two": [
            "average cost for two",
            "cost for two",
            "approx_cost(for two people)",
            "price_for_two",
        ],
        "rating": ["aggregate rating", "rating", "votes_rating", "user_rating", "rate"],
    }

    for canonical, aliases in candidates.items():
        if canonical in df.columns:
            continue
        for alias in aliases:
            source = normalized_to_original.get(alias)
            if source:
                mapping[source] = canonical
                break

    if mapping:
        df = df.rename(columns=mapping)
    return df


def _ensure_required_columns(df: pd.DataFrame) -> None:
    missing = [col for col in DEFAULT_REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        joined = ", ".join(missing)
        raise ValueError(f"Missing required columns after normalization: {joined}")


def _is_non_empty_text(value: Any) -> bool:
    normalized = _normalize_spaces(value)
    return bool(normalized) and normalized.lower() != "nan"


@dataclass
class PipelineReport:
    raw_rows: int
    dropped_missing_required: int
    dropped_invalid_rating: int
    dropped_invalid_cost: int
    deduplicated_rows: int
    output_rows: int
    output_file: Path


class Phase1Pipeline:
    """Pipeline for loading, cleaning, and exporting restaurant records."""

    def __init__(
        self,
        dataset_id: str,
        split: str,
        paths: Phase1Paths,
        min_rating: float = 0.0,
        max_rating: float = 5.0,
    ) -> None:
        self.dataset_id = dataset_id
        self.split = split
        self.paths = paths
        self.min_rating = min_rating
        self.max_rating = max_rating

    def load_from_huggingface(self) -> pd.DataFrame:
        try:
            from datasets import load_dataset
        except ImportError as exc:
            raise RuntimeError(
                "Missing dependency 'datasets'. Install requirements before running."
            ) from exc

        dataset = load_dataset(self.dataset_id, split=self.split)
        df = dataset.to_pandas()
        self.paths.raw_dir.mkdir(parents=True, exist_ok=True)
        df.to_csv(self.paths.raw_export_path, index=False)
        return df

    def load_from_csv(self, csv_path: Path) -> pd.DataFrame:
        if not csv_path.exists():
            raise FileNotFoundError(f"Input CSV not found: {csv_path}")
        return pd.read_csv(csv_path)

    def transform(self, raw_df: pd.DataFrame) -> tuple[pd.DataFrame, PipelineReport]:
        df = _rename_known_columns(raw_df.copy())
        _ensure_required_columns(df)

        raw_rows = len(df)

        for col in ["restaurant_name", "location", "cuisines", "cost_for_two", "rating"]:
            if col not in df.columns:
                df[col] = None

        df["restaurant_name"] = df["restaurant_name"].map(_normalize_spaces)
        df["location_raw"] = df["location"].map(_normalize_spaces)
        df["location"] = df["location"].map(_normalize_location)
        df["cuisine_tokens"] = df["cuisines"].map(_split_cuisines)
        df["cuisines"] = df["cuisine_tokens"].map(lambda items: ", ".join(items))

        before_required_drop = len(df)
        for required_col in DEFAULT_REQUIRED_COLUMNS:
            df = df[df[required_col].map(_is_non_empty_text)]
        dropped_missing_required = before_required_drop - len(df)

        df["rating"] = df["rating"].map(_extract_numeric)
        df["cost_for_two"] = df["cost_for_two"].map(_extract_numeric)

        before_rating_drop = len(df)
        df = df[df["rating"].notna()]
        df = df[(df["rating"] >= self.min_rating) & (df["rating"] <= self.max_rating)]
        dropped_invalid_rating = before_rating_drop - len(df)

        before_cost_drop = len(df)
        df = df[df["cost_for_two"].notna() & (df["cost_for_two"] >= 0)]
        dropped_invalid_cost = before_cost_drop - len(df)

        df["restaurant_name_normalized"] = (
            df["restaurant_name"].str.lower().map(_normalize_spaces)
        )
        if df.empty:
            df["restaurant_id"] = pd.Series(dtype="string")
        else:
            df["restaurant_id"] = df.apply(
                lambda row: _build_restaurant_id(
                    name=row["restaurant_name_normalized"],
                    location=row["location"],
                    cuisines=row["cuisine_tokens"],
                ),
                axis=1,
            )

        dedup_before = len(df)
        df = df.sort_values(by=["rating", "cost_for_two"], ascending=[False, True])
        df = df.drop_duplicates(subset=["restaurant_id"], keep="first")
        deduplicated_rows = dedup_before - len(df)

        if df.empty:
            df["source_row_hash"] = pd.Series(dtype="string")
        else:
            df["source_row_hash"] = df.apply(
                lambda row: _hash_row(
                    [
                        str(row["restaurant_name"]),
                        str(row["location_raw"]),
                        str(row["cuisines"]),
                        str(row["rating"]),
                        str(row["cost_for_two"]),
                    ]
                ),
                axis=1,
            )

        processed_df = df[DEFAULT_OUTPUT_COLUMNS].reset_index(drop=True)
        self.paths.processed_dir.mkdir(parents=True, exist_ok=True)
        processed_df.to_csv(self.paths.processed_export_path, index=False)

        report = PipelineReport(
            raw_rows=raw_rows,
            dropped_missing_required=dropped_missing_required,
            dropped_invalid_rating=dropped_invalid_rating,
            dropped_invalid_cost=dropped_invalid_cost,
            deduplicated_rows=deduplicated_rows,
            output_rows=len(processed_df),
            output_file=self.paths.processed_export_path,
        )
        return processed_df, report


def _arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run Phase 1 (ingestion + preprocessing) for Zomato use case."
    )
    parser.add_argument(
        "--dataset-id",
        default="ManikaSaini/zomato-restaurant-recommendation",
        help="Hugging Face dataset id.",
    )
    parser.add_argument(
        "--split",
        default="train",
        help="Dataset split to load from Hugging Face.",
    )
    parser.add_argument(
        "--input-csv",
        default="",
        help="Optional local CSV path. If provided, skips Hugging Face download.",
    )
    parser.add_argument(
        "--data-dir",
        default="data",
        help="Base data directory containing raw and processed folders.",
    )
    return parser


def main() -> None:
    parser = _arg_parser()
    args = parser.parse_args()

    data_dir = Path(args.data_dir)
    paths = Phase1Paths(
        raw_dir=data_dir / "raw",
        processed_dir=data_dir / "processed",
    )

    pipeline = Phase1Pipeline(
        dataset_id=args.dataset_id,
        split=args.split,
        paths=paths,
    )

    if args.input_csv:
        raw_df = pipeline.load_from_csv(Path(args.input_csv))
    else:
        raw_df = pipeline.load_from_huggingface()

    _, report = pipeline.transform(raw_df)

    print("Phase 1 pipeline completed.")
    print(f"Raw rows: {report.raw_rows}")
    print(f"Dropped (missing required): {report.dropped_missing_required}")
    print(f"Dropped (invalid rating): {report.dropped_invalid_rating}")
    print(f"Dropped (invalid cost): {report.dropped_invalid_cost}")
    print(f"Deduplicated rows: {report.deduplicated_rows}")
    print(f"Output rows: {report.output_rows}")
    print(f"Processed file: {report.output_file}")


if __name__ == "__main__":
    main()

