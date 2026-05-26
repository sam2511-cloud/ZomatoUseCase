"""Prompt construction for phase 4 LLM reasoning."""

from __future__ import annotations

import json

from .schemas import CandidateInput, RecommendationRequest


def build_recommendation_prompt(request: RecommendationRequest) -> str:
    """Build a structured prompt for ranking and explaining candidates."""
    candidate_rows: list[dict] = []
    for c in request.candidates:
        candidate_rows.append(
            {
                "restaurant_id": c.restaurant_id,
                "restaurant_name": c.restaurant_name,
                "location": c.location,
                "cuisines": c.cuisines,
                "rating": c.rating,
                "cost_for_two": c.cost_for_two,
                "retrieval_score": c.retrieval_score,
            }
        )

    prompt = {
        "task": "Rank restaurants and explain why each option fits the user preferences.",
        "strict_requirements": [
            "Use only provided candidates.",
            "Do not invent restaurants or fields.",
            "Return exactly top_k recommendations.",
            "Keep each explanation concise and user-friendly.",
        ],
        "preference": request.preference.model_dump(),
        "top_k": request.top_k,
        "candidates": candidate_rows,
        "output_schema": {
            "summary": "string",
            "recommendations": [
                {
                    "rank": "integer",
                    "restaurant_id": "string",
                    "restaurant_name": "string",
                    "explanation": "string",
                    "match_score": "float 0..1",
                }
            ],
        },
    }
    return json.dumps(prompt, indent=2)


def build_fallback_explanation(
    candidate: CandidateInput, preference_location: str, preference_cuisines: list[str]
) -> str:
    cuisine_hint = ", ".join(preference_cuisines) if preference_cuisines else "your cuisine preference"
    return (
        f"{candidate.restaurant_name} is in {preference_location}, matches {cuisine_hint}, "
        f"has rating {candidate.rating:.1f}, and estimated cost for two of {candidate.cost_for_two:.0f}."
    )

