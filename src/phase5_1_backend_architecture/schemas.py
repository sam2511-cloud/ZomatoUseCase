"""Schemas for the Phase 5.1 unified backend gateway."""

from __future__ import annotations

from typing import Optional

from pydantic import BaseModel, Field

from phase2_user_interaction.schemas import BudgetTier, StructuredPreference
from phase4_llm_recommendation.schemas import RecommendationResponse
from phase5_presentation_experience.schemas import (
    QuickFilters,
    RecommendationView,
    ViewMode,
)


# ---------------------------------------------------------------------------
# Unified end-to-end request
# ---------------------------------------------------------------------------

class UnifiedRecommendationRequest(BaseModel):
    """Single request payload that drives the full pipeline (Phase 2-5)."""

    # Phase 2 – user preferences
    location: str = Field(..., min_length=2, max_length=100)
    budget: BudgetTier
    cuisine: str = Field(..., min_length=2, max_length=100)
    minimum_rating: float = Field(..., ge=0.0, le=5.0)
    additional_preferences: Optional[str] = Field(default="")

    # Phase 3 – retrieval options
    candidate_top_n: int = Field(default=20, ge=1, le=100)

    # Phase 4 – recommendation options
    recommendation_top_k: int = Field(default=5, ge=1, le=20)

    # Phase 5 – presentation options
    view_mode: ViewMode = ViewMode.cards
    filters: QuickFilters = QuickFilters()
    include_comparison_summary: bool = True


# ---------------------------------------------------------------------------
# Unified end-to-end response
# ---------------------------------------------------------------------------

class PipelineStageStatus(BaseModel):
    """Status of a single pipeline stage."""

    phase: str
    success: bool
    detail: str = ""


class UnifiedRecommendationResponse(BaseModel):
    """Full pipeline response including intermediate metadata."""

    # Final user-facing view from Phase 5
    view: RecommendationView

    # Intermediate metadata for debugging / monitoring
    structured_preference: StructuredPreference | None = None
    candidate_count: int = 0
    recommendation_response: RecommendationResponse | None = None
    stage_statuses: list[PipelineStageStatus] = []


# ---------------------------------------------------------------------------
# Health / info
# ---------------------------------------------------------------------------

class GatewayHealthResponse(BaseModel):
    """Health check for the unified gateway."""

    status: str
    phases_available: list[str]
