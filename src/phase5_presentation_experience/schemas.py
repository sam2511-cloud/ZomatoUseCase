"""Schemas for Phase 5 presentation and experience layer."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field

from phase4_llm_recommendation.schemas import RecommendationResponse


class ViewMode(str, Enum):
    cards = "cards"
    list = "list"
    table = "table"


class QuickFilters(BaseModel):
    """Optional filters for user-side result refinement."""

    min_match_score: float = Field(default=0.0, ge=0.0, le=1.0)
    max_cost_for_two: Optional[float] = Field(default=None, ge=0.0)
    search_text: str = ""


class PresentationRequest(BaseModel):
    """Input payload to generate user-facing recommendation view."""

    recommendation_response: RecommendationResponse
    view_mode: ViewMode = ViewMode.cards
    filters: QuickFilters = QuickFilters()
    include_comparison_summary: bool = True


class RecommendationCard(BaseModel):
    """Card/list/table row model for a recommendation."""

    rank: int
    title: str
    subtitle: str
    rating: float
    estimated_cost_for_two: float
    match_score: float
    explanation: str


class EmptyState(BaseModel):
    """Represents an empty output state for UI rendering."""

    title: str
    message: str
    suggestions: list[str]


class ErrorState(BaseModel):
    """Represents an error output state for UI rendering."""

    title: str
    message: str
    action_hint: str


class RecommendationView(BaseModel):
    """User-facing view payload for the frontend."""

    view_mode: ViewMode
    headline: str
    comparison_summary: str
    items: list[RecommendationCard]
    empty_state: EmptyState | None
    error_state: ErrorState | None

