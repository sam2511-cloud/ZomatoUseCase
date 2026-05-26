"""FastAPI app for Phase 4 recommendation layer."""

from __future__ import annotations

from fastapi import FastAPI

from .schemas import RecommendationRequest, RecommendationResponse
from .service import RecommendationService


app = FastAPI(
    title="Zomato Use Case - Phase 4 Recommendation API",
    version="0.1.0",
)

service = RecommendationService()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/recommendations/generate", response_model=RecommendationResponse)
def generate_recommendations(payload: RecommendationRequest) -> RecommendationResponse:
    return service.generate(payload)

