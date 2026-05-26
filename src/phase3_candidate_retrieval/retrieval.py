"""Rule-based filtering and scoring for Phase 3."""

from __future__ import annotations

import ast
from pathlib import Path

import pandas as pd

from phase2_user_interaction.schemas import StructuredPreference

from .schemas import CandidateRestaurant, CandidateRetrievalResponse


def _parse_cuisine_tokens(value: object) -> list[str]:
    if value is None or (isinstance(value, float) and pd.isna(value)):
        return []
    if isinstance(value, list):
        return [str(x).strip().lower() for x in value if str(x).strip()]

    text = str(value).strip()
    if not text:
        return []

    # Try to parse list-like strings emitted by CSV serialization.
    try:
        parsed = ast.literal_eval(text)
        if isinstance(parsed, list):
            return [str(x).strip().lower() for x in parsed if str(x).strip()]
    except (ValueError, SyntaxError):
        pass

    normalized = text.lower()
    for token in [",", "/", "|", ";", "&"]:
        normalized = normalized.replace(token, ",")
    return sorted({part.strip() for part in normalized.split(",") if part.strip()})


class CandidateRetrievalEngine:
    """Loads processed data, filters candidates, and applies pre-ranking."""

    def __init__(self, processed_csv_path: Path) -> None:
        self.processed_csv_path = processed_csv_path

    def _load_data(self) -> pd.DataFrame:
        if not self.processed_csv_path.exists():
            raise FileNotFoundError(
                f"Processed dataset not found: {self.processed_csv_path}. "
                "Run Phase 1 first."
            )

        df = pd.read_csv(self.processed_csv_path)
        expected_cols = {
            "restaurant_id",
            "restaurant_name",
            "location",
            "cuisines",
            "cuisine_tokens",
            "cost_for_two",
            "rating",
        }
        missing = expected_cols - set(df.columns)
        if missing:
            raise ValueError(f"Processed dataset missing columns: {', '.join(sorted(missing))}")

        df["location"] = df["location"].fillna("").astype(str).str.lower().str.strip()
        df["rating"] = pd.to_numeric(df["rating"], errors="coerce")
        df["cost_for_two"] = pd.to_numeric(df["cost_for_two"], errors="coerce")
        df["cuisine_tokens_parsed"] = df["cuisine_tokens"].map(_parse_cuisine_tokens)
        return df

    @staticmethod
    def _apply_rule_filters(df: pd.DataFrame, preference: StructuredPreference) -> pd.DataFrame:
        min_budget, max_budget = preference.budget_range
        preferred_cuisines = set(preference.cuisine_tokens)

        filtered = df[df["location"] == preference.location_normalized]
        filtered = filtered[filtered["rating"] >= preference.minimum_rating]
        filtered = filtered[
            (filtered["cost_for_two"] >= min_budget) & (filtered["cost_for_two"] <= max_budget)
        ]
        if preferred_cuisines:
            filtered = filtered[
                filtered["cuisine_tokens_parsed"].map(
                    lambda row_tokens: bool(set(row_tokens).intersection(preferred_cuisines))
                )
            ]
        return filtered.copy()

    @staticmethod
    def _score_candidates(filtered_df: pd.DataFrame, preference: StructuredPreference) -> pd.DataFrame:
        if filtered_df.empty:
            return filtered_df

        preferred_cuisines = set(preference.cuisine_tokens)
        min_budget, max_budget = preference.budget_range
        budget_mid = (min_budget + max_budget) / 2.0
        budget_span = max(max_budget - min_budget, 1)

        filtered_df["rating_score"] = (filtered_df["rating"].clip(0, 5)) / 5.0
        filtered_df["budget_score"] = 1.0 - (
            (filtered_df["cost_for_two"] - budget_mid).abs() / budget_span
        )
        filtered_df["budget_score"] = filtered_df["budget_score"].clip(0, 1)
        filtered_df["cuisine_score"] = filtered_df["cuisine_tokens_parsed"].map(
            lambda row_tokens: (
                len(set(row_tokens).intersection(preferred_cuisines)) / max(len(preferred_cuisines), 1)
            )
        )

        # Weighted pre-score before passing to Phase 4 (LLM reasoning/ranking).
        filtered_df["retrieval_score"] = (
            (0.5 * filtered_df["rating_score"])
            + (0.3 * filtered_df["cuisine_score"])
            + (0.2 * filtered_df["budget_score"])
        )
        return filtered_df.sort_values(
            by=["retrieval_score", "rating", "cost_for_two"],
            ascending=[False, False, True],
        )

    @staticmethod
    def _format_candidates(scored_df: pd.DataFrame, top_n: int) -> list[CandidateRestaurant]:
        if scored_df.empty:
            return []
        top_df = scored_df.head(top_n)
        results: list[CandidateRestaurant] = []
        for _, row in top_df.iterrows():
            results.append(
                CandidateRestaurant(
                    restaurant_id=str(row["restaurant_id"]),
                    restaurant_name=str(row["restaurant_name"]),
                    location=str(row["location"]),
                    cuisines=str(row["cuisines"]),
                    rating=float(row["rating"]),
                    cost_for_two=float(row["cost_for_two"]),
                    retrieval_score=round(float(row["retrieval_score"]), 4),
                    score_breakdown={
                        "rating_score": round(float(row["rating_score"]), 4),
                        "cuisine_score": round(float(row["cuisine_score"]), 4),
                        "budget_score": round(float(row["budget_score"]), 4),
                    },
                )
            )
        return results

    def retrieve(
        self, preference: StructuredPreference, top_n: int = 20
    ) -> CandidateRetrievalResponse:
        df = self._load_data()
        filtered = self._apply_rule_filters(df, preference)
        scored = self._score_candidates(filtered, preference)
        candidates = self._format_candidates(scored, top_n=top_n)
        return CandidateRetrievalResponse(
            total_records=len(df),
            filtered_records=len(filtered),
            returned_records=len(candidates),
            candidates=candidates,
        )

