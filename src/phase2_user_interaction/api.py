"""FastAPI app for Phase 2 user interaction layer."""

from __future__ import annotations

from fastapi import FastAPI
from pydantic import BaseModel

from .mapper import map_to_structured_preference
from .schemas import StructuredPreference, UserPreferenceInput


class HealthResponse(BaseModel):
    status: str


app = FastAPI(
    title="Zomato Use Case - Phase 2 User Interaction API",
    version="0.1.0",
)


@app.get("/health", response_model=HealthResponse)
def health() -> HealthResponse:
    return HealthResponse(status="ok")


@app.post("/preferences/validate-and-map", response_model=StructuredPreference)
def validate_and_map_preferences(payload: UserPreferenceInput) -> StructuredPreference:
    return map_to_structured_preference(payload)

