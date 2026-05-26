"""Application service for Phase 4 recommendation generation."""

from __future__ import annotations

from .connector import LLMConnector
from .guardrails import enforce_guardrails
from .parser import parse_llm_output
from .prompt_builder import build_recommendation_prompt
from .schemas import RecommendationRequest, RecommendationResponse


class RecommendationService:
    """Orchestrates prompt building, LLM generation, parsing, and guardrails."""

    def __init__(self, connector: LLMConnector | None = None) -> None:
        self.connector = connector or LLMConnector()

    def generate(self, request: RecommendationRequest) -> RecommendationResponse:
        if not request.candidates:
            return RecommendationResponse(
                used_fallback=True,
                summary="No candidates available for recommendation.",
                recommendations=[],
            )

        prompt = build_recommendation_prompt(request)
        raw = self.connector.generate(prompt=prompt, request=request)

        parsed = parse_llm_output(raw)
        recommendations, used_fallback = enforce_guardrails(parsed, request)

        return RecommendationResponse(
            used_fallback=used_fallback,
            summary=str(parsed.get("summary", "Recommendations generated.")),
            recommendations=recommendations,
        )

