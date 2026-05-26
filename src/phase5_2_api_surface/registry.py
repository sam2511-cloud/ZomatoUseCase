"""API surface registry – canonical list of all phase endpoints.

This module is the single source of truth for every endpoint exposed
across Phases 2-5 and the Phase 5.1 unified gateway.
"""

from __future__ import annotations

from .schemas import APIRegistry, APISurfaceHealth, EndpointInfo, PhaseHealthStatus

# ---------------------------------------------------------------------------
# Canonical endpoint catalogue
# ---------------------------------------------------------------------------

PHASE_ENDPOINTS: list[EndpointInfo] = [
    # Phase 2 – User Interaction
    EndpointInfo(
        method="GET",
        path="/health",
        phase="phase2_user_interaction",
        summary="Phase 2 health check.",
    ),
    EndpointInfo(
        method="POST",
        path="/preferences/validate-and-map",
        phase="phase2_user_interaction",
        summary="Validate user preferences and map to structured internal schema.",
    ),

    # Phase 3 – Candidate Retrieval
    EndpointInfo(
        method="GET",
        path="/health",
        phase="phase3_candidate_retrieval",
        summary="Phase 3 health check.",
    ),
    EndpointInfo(
        method="POST",
        path="/candidates/retrieve",
        phase="phase3_candidate_retrieval",
        summary="Retrieve and pre-rank candidate restaurants from the processed dataset.",
    ),

    # Phase 4 – LLM Recommendation
    EndpointInfo(
        method="GET",
        path="/health",
        phase="phase4_llm_recommendation",
        summary="Phase 4 health check.",
    ),
    EndpointInfo(
        method="POST",
        path="/recommendations/generate",
        phase="phase4_llm_recommendation",
        summary="Generate ranked recommendations with LLM reasoning and explanations.",
    ),

    # Phase 5 – Presentation & Experience
    EndpointInfo(
        method="GET",
        path="/health",
        phase="phase5_presentation_experience",
        summary="Phase 5 health check.",
    ),
    EndpointInfo(
        method="POST",
        path="/presentation/render",
        phase="phase5_presentation_experience",
        summary="Render recommendation results into a user-facing view payload.",
    ),

    # Phase 5.1 – Unified Gateway
    EndpointInfo(
        method="GET",
        path="/health",
        phase="phase5_1_backend_architecture",
        summary="Unified gateway health check.",
    ),
    EndpointInfo(
        method="POST",
        path="/recommend",
        phase="phase5_1_backend_architecture",
        summary="Run the full pipeline (Phase 2→3→4→5) in a single request.",
    ),
]

# Phase service ports (as configured in run_phaseN.py scripts)
PHASE_PORTS: dict[str, int] = {
    "phase2_user_interaction": 8000,
    "phase3_candidate_retrieval": 8001,
    "phase4_llm_recommendation": 8002,
    "phase5_presentation_experience": 8003,
    "phase5_1_backend_architecture": 8080,
}


def get_api_registry() -> APIRegistry:
    """Return the complete API endpoint registry."""
    return APIRegistry(
        total_endpoints=len(PHASE_ENDPOINTS),
        endpoints=PHASE_ENDPOINTS,
    )


def get_api_surface_health() -> APISurfaceHealth:
    """Return aggregated health status for all phase services."""
    phases = []
    for phase, port in PHASE_PORTS.items():
        phases.append(
            PhaseHealthStatus(
                phase=phase,
                status="registered",
                port=port,
                base_url=f"http://localhost:{port}",
            )
        )
    return APISurfaceHealth(
        gateway_status="ok",
        phases=phases,
    )
