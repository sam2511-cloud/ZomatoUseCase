"""Schemas for Phase 4 recommendation layer."""

from __future__ import annotations

from pydantic import BaseModel, Field

from phase2_user_interaction.schemas import StructuredPreference


class CandidateInput(BaseModel):
    """Candidate restaurant record from Phase 3."""

    restaurant_id: str
    restaurant_name: str
    location: str
    cuisines: str
    rating: float
    cost_for_two: float
    retrieval_score: float = Field(default=0.0, ge=0.0)


class RecommendationRequest(BaseModel):
    """Request payload for Phase 4 recommendation generation."""

    preference: StructuredPreference
    candidates: list[CandidateInput]
    top_k: int = Field(default=5, ge=1, le=20)


class RecommendationItem(BaseModel):
    """Final recommendation item with explanation."""

    rank: int
    restaurant_id: str
    restaurant_name: str
    rating: float
    cost_for_two: float
    explanation: str
    match_score: float


class RecommendationResponse(BaseModel):
    """Phase 4 response payload."""

    used_fallback: bool
    summary: str
    recommendations: list[RecommendationItem]

