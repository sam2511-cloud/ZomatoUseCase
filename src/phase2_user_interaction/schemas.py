"""Schemas for Phase 2 user interaction layer."""

from __future__ import annotations

from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field, field_validator


class BudgetTier(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


class UserPreferenceInput(BaseModel):
    """Input schema from API/UI."""

    location: str = Field(..., min_length=2, max_length=100)
    budget: BudgetTier
    cuisine: str = Field(..., min_length=2, max_length=100)
    minimum_rating: float = Field(..., ge=0.0, le=5.0)
    additional_preferences: Optional[str] = Field(default="")

    @field_validator("location", "cuisine", "additional_preferences", mode="before")
    @classmethod
    def normalize_spaces(cls, value: str | None) -> str:
        if value is None:
            return ""
        normalized = " ".join(str(value).split())
        return normalized.strip()


class StructuredPreference(BaseModel):
    """Mapped internal representation for downstream phases."""

    location_raw: str
    location_normalized: str
    budget_tier: BudgetTier
    budget_range: tuple[int, int]
    cuisine_raw: str
    cuisine_tokens: list[str]
    minimum_rating: float
    additional_preferences: list[str]

