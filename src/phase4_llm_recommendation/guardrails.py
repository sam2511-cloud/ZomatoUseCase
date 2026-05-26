"""Guardrails and fallback handling for Phase 4 outputs."""

from __future__ import annotations

from .prompt_builder import build_fallback_explanation
from .schemas import CandidateInput, RecommendationItem, RecommendationRequest


def _candidate_index(candidates: list[CandidateInput]) -> dict[str, CandidateInput]:
    return {c.restaurant_id: c for c in candidates}


def enforce_guardrails(parsed: dict, request: RecommendationRequest) -> tuple[list[RecommendationItem], bool]:
    """
    Validate and normalize recommendation output.

    Returns tuple: (recommendations, used_fallback)
    """
    by_id = _candidate_index(request.candidates)
    unique_ids: set[str] = set()
    recommendations: list[RecommendationItem] = []
    used_fallback = False

    for row in parsed.get("recommendations", []):
        if not isinstance(row, dict):
            used_fallback = True
            continue

        restaurant_id = str(row.get("restaurant_id", "")).strip()
        if not restaurant_id or restaurant_id not in by_id or restaurant_id in unique_ids:
            used_fallback = True
            continue

        candidate = by_id[restaurant_id]
        explanation = str(row.get("explanation", "")).strip()
        if not explanation:
            explanation = build_fallback_explanation(
                candidate=candidate,
                preference_location=request.preference.location_normalized,
                preference_cuisines=request.preference.cuisine_tokens,
            )
            used_fallback = True

        raw_match = row.get("match_score", candidate.retrieval_score)
        try:
            match_score = float(raw_match)
        except (TypeError, ValueError):
            match_score = candidate.retrieval_score
            used_fallback = True
        match_score = min(max(match_score, 0.0), 1.0)

        unique_ids.add(restaurant_id)
        recommendations.append(
            RecommendationItem(
                rank=len(recommendations) + 1,
                restaurant_id=restaurant_id,
                restaurant_name=candidate.restaurant_name,
                rating=float(candidate.rating),
                cost_for_two=float(candidate.cost_for_two),
                explanation=explanation,
                match_score=round(match_score, 4),
            )
        )
        if len(recommendations) >= request.top_k:
            break

    if len(recommendations) < request.top_k:
        used_fallback = True
        remaining = [c for c in request.candidates if c.restaurant_id not in unique_ids]
        remaining_sorted = sorted(
            remaining,
            key=lambda c: (c.retrieval_score, c.rating, -c.cost_for_two),
            reverse=True,
        )
        for candidate in remaining_sorted:
            recommendations.append(
                RecommendationItem(
                    rank=len(recommendations) + 1,
                    restaurant_id=candidate.restaurant_id,
                    restaurant_name=candidate.restaurant_name,
                    rating=float(candidate.rating),
                    cost_for_two=float(candidate.cost_for_two),
                    explanation=build_fallback_explanation(
                        candidate=candidate,
                        preference_location=request.preference.location_normalized,
                        preference_cuisines=request.preference.cuisine_tokens,
                    ),
                    match_score=round(min(max(candidate.retrieval_score, 0.0), 1.0), 4),
                )
            )
            if len(recommendations) >= request.top_k:
                break

    return recommendations, used_fallback

