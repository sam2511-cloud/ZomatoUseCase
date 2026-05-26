"""Schemas for Phase 3 candidate retrieval layer."""

from __future__ import annotations

from pydantic import BaseModel, Field

from phase2_user_interaction.schemas import StructuredPreference


class RetrievalRequest(BaseModel):
    """Input options for candidate retrieval."""

    top_n: int = Field(default=20, ge=1, le=100)


class CandidateRetrievalRequest(BaseModel):
    """Request schema for candidate retrieval endpoint."""

    preference: StructuredPreference
    options: RetrievalRequest = RetrievalRequest()


class CandidateRestaurant(BaseModel):
    """Candidate record returned by phase 3."""

    restaurant_id: str
    restaurant_name: str
    location: str
    cuisines: str
    rating: float
    cost_for_two: float
    retrieval_score: float
    score_breakdown: dict[str, float]


class CandidateRetrievalResponse(BaseModel):
    """Output payload containing shortlisted candidates."""

    total_records: int
    filtered_records: int
    returned_records: int
    candidates: list[CandidateRestaurant]

