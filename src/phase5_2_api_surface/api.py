"""FastAPI app for Phase 5.2 – unified API surface.

Mounts all individual phase routers under a single application so
the entire API surface is browsable from one Swagger UI.
"""

from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from phase2_user_interaction.api import app as phase2_app
from phase3_candidate_retrieval.api import app as phase3_app
from phase4_llm_recommendation.api import app as phase4_app
from phase5_presentation_experience.api import app as phase5_app
from phase5_1_backend_architecture.api import app as phase5_1_app

from .cors import cors_allow_credentials, cors_allow_origins
from .registry import get_api_registry, get_api_surface_health
from .schemas import APIRegistry, APISurfaceHealth

app = FastAPI(
    title="Zomato Use Case – Phase 5.2 Unified API Surface",
    version="0.1.0",
    description=(
        "Aggregated API surface that mounts every phase service under one "
        "application. Browse /docs for the full Swagger UI."
    ),
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_allow_origins(),
    allow_credentials=cors_allow_credentials(),
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Mount sub-applications ────────────────────────────────────────────
app.mount("/phase2", phase2_app)
app.mount("/phase3", phase3_app)
app.mount("/phase4", phase4_app)
app.mount("/phase5", phase5_app)
app.mount("/gateway", phase5_1_app)


# ── Root-level endpoints ──────────────────────────────────────────────

@app.get("/")
def root() -> dict[str, str]:
    """Lightweight root probe for Render and uptime checks."""
    return {"status": "ok", "service": "zomato-api"}


@app.get("/health", response_model=APISurfaceHealth)
def health() -> APISurfaceHealth:
    """Aggregated health status for the entire API surface."""
    return get_api_surface_health()


@app.get("/registry", response_model=APIRegistry)
def registry() -> APIRegistry:
    """Return the complete API endpoint catalogue."""
    return get_api_registry()
