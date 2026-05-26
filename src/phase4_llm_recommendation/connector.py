"""LLM connector abstraction for phase 4 using Groq."""

from __future__ import annotations

import json
import os
from typing import Any

from dotenv import load_dotenv
from groq import Groq

from .schemas import RecommendationRequest


class LLMConnector:
    """
    Connector abstraction for recommendation generation.

    Primary mode uses Groq Chat Completions.
    Falls back to deterministic local generation if Groq is unavailable.
    """

    def __init__(self) -> None:
        load_dotenv()
        self.mode = os.getenv("PHASE4_LLM_MODE", "groq").lower()
        self.groq_model = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")
        self.groq_api_key = os.getenv("GROQ_API_KEY", "").strip()
        self.client = Groq(api_key=self.groq_api_key) if self.groq_api_key else None

    def generate(self, prompt: str, request: RecommendationRequest) -> str:
        if self.mode == "groq" and self.client is not None:
            try:
                return self._generate_groq(prompt=prompt)
            except Exception:
                return self._generate_local(request)

        if self.mode == "local":
            return self._generate_local(request)
        return self._generate_local(request)

    def _generate_groq(self, prompt: str) -> str:
        response: Any = self.client.chat.completions.create(
            model=self.groq_model,
            temperature=0.2,
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a restaurant recommendation assistant. "
                        "Return strictly valid JSON matching the output_schema."
                    ),
                },
                {"role": "user", "content": prompt},
            ],
        )
        return response.choices[0].message.content or "{}"

    @staticmethod
    def _generate_local(request: RecommendationRequest) -> str:
        sorted_candidates = sorted(
            request.candidates,
            key=lambda c: (c.retrieval_score, c.rating, -c.cost_for_two),
            reverse=True,
        )
        picked = sorted_candidates[: request.top_k]

        recommendations = []
        for index, c in enumerate(picked, start=1):
            match_score = min(
                1.0,
                max(0.0, (0.6 * c.retrieval_score) + (0.4 * (c.rating / 5.0))),
            )
            explanation = (
                f"Strong fit for {request.preference.location_normalized} with "
                f"rating {c.rating:.1f} and cost for two around {c.cost_for_two:.0f}. "
                f"Cuisine profile includes {c.cuisines}."
            )
            recommendations.append(
                {
                    "rank": index,
                    "restaurant_id": c.restaurant_id,
                    "restaurant_name": c.restaurant_name,
                    "explanation": explanation,
                    "match_score": round(match_score, 4),
                }
            )

        payload = {
            "summary": f"Top {len(recommendations)} recommendations generated for your preferences.",
            "recommendations": recommendations,
        }
        return json.dumps(payload)

