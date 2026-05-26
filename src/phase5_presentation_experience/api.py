"""FastAPI app for Phase 5 presentation and experience layer."""

from __future__ import annotations

from fastapi import FastAPI

from .schemas import PresentationRequest, RecommendationView
from .service import PresentationService


app = FastAPI(
    title="Zomato Use Case - Phase 5 Presentation API",
    version="0.1.0",
)

service = PresentationService()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/presentation/render", response_model=RecommendationView)
def render_presentation(payload: PresentationRequest) -> RecommendationView:
    return service.build_view(payload)

