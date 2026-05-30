"""FastAPI app for Phase 5.1 – unified backend gateway.

Exposes a single endpoint that drives the full recommendation pipeline
(Phase 2 → 3 → 4 → 5) and per-phase health checks.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from phase5_2_api_surface.cors import cors_allow_credentials, cors_allow_origins

from .schemas import GatewayHealthResponse, UnifiedRecommendationRequest, UnifiedRecommendationResponse
from .service import PipelineOrchestrator

app = FastAPI(
    title="Zomato Use Case – Phase 5.1 Unified Backend Gateway",
    version="0.1.0",
    description=(
        "Single entry-point API that orchestrates the entire recommendation "
        "pipeline: preference validation → candidate retrieval → LLM reasoning → "
        "presentation rendering."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_allow_origins(),
    allow_credentials=cors_allow_credentials(),
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = PipelineOrchestrator()

AVAILABLE_PHASES = [
    "phase1_data_pipeline",
    "phase2_user_interaction",
    "phase3_candidate_retrieval",
    "phase4_llm_recommendation",
    "phase5_presentation_experience",
]


@app.get("/health", response_model=GatewayHealthResponse)
def health() -> GatewayHealthResponse:
    return GatewayHealthResponse(
        status="ok",
        phases_available=AVAILABLE_PHASES,
    )


@app.post("/recommend", response_model=UnifiedRecommendationResponse)
def recommend(payload: UnifiedRecommendationRequest) -> UnifiedRecommendationResponse:
    """Run the full pipeline and return a unified response."""
    return orchestrator.run(payload)
