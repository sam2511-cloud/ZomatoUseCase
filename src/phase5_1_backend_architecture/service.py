"""Orchestration service for the unified backend pipeline.

Executes Phase 2 → Phase 3 → Phase 4 → Phase 5 in sequence,
collecting status and intermediate results at each stage.
"""

from __future__ import annotations

from pathlib import Path

from phase2_user_interaction.mapper import map_to_structured_preference
from phase2_user_interaction.schemas import StructuredPreference, UserPreferenceInput
from phase3_candidate_retrieval.retrieval import CandidateRetrievalEngine
from phase4_llm_recommendation.schemas import (
    CandidateInput,
    RecommendationRequest,
    RecommendationResponse,
)
from phase4_llm_recommendation.service import RecommendationService
from phase5_presentation_experience.schemas import (
    ErrorState,
    PresentationRequest,
    RecommendationView,
    ViewMode,
)
from phase5_presentation_experience.service import PresentationService

from runtime_paths import processed_csv_path

from .schemas import (
    PipelineStageStatus,
    UnifiedRecommendationRequest,
    UnifiedRecommendationResponse,
)


DEFAULT_PROCESSED_CSV = processed_csv_path()


class PipelineOrchestrator:
    """Runs the full recommendation pipeline end-to-end."""

    def __init__(
        self,
        processed_csv_path: Path = DEFAULT_PROCESSED_CSV,
    ) -> None:
        self.processed_csv_path = processed_csv_path
        self.recommendation_service = RecommendationService()
        self.presentation_service = PresentationService()

    # ------------------------------------------------------------------
    # Public entry-point
    # ------------------------------------------------------------------

    def run(self, request: UnifiedRecommendationRequest) -> UnifiedRecommendationResponse:
        """Execute the full pipeline and return a unified response."""

        stages: list[PipelineStageStatus] = []
        structured_pref: StructuredPreference | None = None
        rec_response: RecommendationResponse | None = None
        candidate_count = 0

        # ── Phase 2: Validate & map preferences ──────────────────────
        try:
            user_input = UserPreferenceInput(
                location=request.location,
                budget=request.budget,
                cuisine=request.cuisine,
                minimum_rating=request.minimum_rating,
                additional_preferences=request.additional_preferences,
            )
            structured_pref = map_to_structured_preference(user_input)
            stages.append(PipelineStageStatus(
                phase="phase2_user_interaction",
                success=True,
                detail="Preferences validated and mapped.",
            ))
        except Exception as exc:
            stages.append(PipelineStageStatus(
                phase="phase2_user_interaction",
                success=False,
                detail=str(exc),
            ))
            return self._error_response(
                stages=stages,
                title="Preference validation failed",
                message=str(exc),
                hint="Check your input values and try again.",
                view_mode=request.view_mode,
            )

        # ── Phase 3: Retrieve candidates ─────────────────────────────
        try:
            engine = CandidateRetrievalEngine(
                processed_csv_path=self.processed_csv_path,
            )
            retrieval_result = engine.retrieve(
                preference=structured_pref,
                top_n=request.candidate_top_n,
            )
            candidate_count = retrieval_result.returned_records
            stages.append(PipelineStageStatus(
                phase="phase3_candidate_retrieval",
                success=True,
                detail=(
                    f"Retrieved {retrieval_result.returned_records} candidates "
                    f"from {retrieval_result.total_records} total records "
                    f"({retrieval_result.filtered_records} passed filters)."
                ),
            ))
        except Exception as exc:
            stages.append(PipelineStageStatus(
                phase="phase3_candidate_retrieval",
                success=False,
                detail=str(exc),
            ))
            return self._error_response(
                stages=stages,
                structured_pref=structured_pref,
                title="Candidate retrieval failed",
                message=str(exc),
                hint="Ensure Phase 1 has been run and the processed dataset exists.",
                view_mode=request.view_mode,
            )

        # ── Phase 4: Generate recommendations ────────────────────────
        try:
            candidate_inputs = [
                CandidateInput(
                    restaurant_id=c.restaurant_id,
                    restaurant_name=c.restaurant_name,
                    location=c.location,
                    cuisines=c.cuisines,
                    rating=c.rating,
                    cost_for_two=c.cost_for_two,
                    retrieval_score=c.retrieval_score,
                )
                for c in retrieval_result.candidates
            ]
            rec_request = RecommendationRequest(
                preference=structured_pref,
                candidates=candidate_inputs,
                top_k=request.recommendation_top_k,
            )
            rec_response = self.recommendation_service.generate(rec_request)
            stages.append(PipelineStageStatus(
                phase="phase4_llm_recommendation",
                success=True,
                detail=(
                    f"Generated {len(rec_response.recommendations)} recommendations"
                    f"{' (fallback)' if rec_response.used_fallback else ''}."
                ),
            ))
        except Exception as exc:
            stages.append(PipelineStageStatus(
                phase="phase4_llm_recommendation",
                success=False,
                detail=str(exc),
            ))
            return self._error_response(
                stages=stages,
                structured_pref=structured_pref,
                candidate_count=candidate_count,
                title="Recommendation generation failed",
                message=str(exc),
                hint="The LLM service may be unavailable. Try again later.",
                view_mode=request.view_mode,
            )

        # ── Phase 5: Build presentation view ─────────────────────────
        try:
            pres_request = PresentationRequest(
                recommendation_response=rec_response,
                view_mode=request.view_mode,
                filters=request.filters,
                include_comparison_summary=request.include_comparison_summary,
            )
            view = self.presentation_service.build_view(pres_request)
            stages.append(PipelineStageStatus(
                phase="phase5_presentation_experience",
                success=True,
                detail=f"Rendered {len(view.items)} items in '{view.view_mode.value}' mode.",
            ))
        except Exception as exc:
            stages.append(PipelineStageStatus(
                phase="phase5_presentation_experience",
                success=False,
                detail=str(exc),
            ))
            return self._error_response(
                stages=stages,
                structured_pref=structured_pref,
                candidate_count=candidate_count,
                rec_response=rec_response,
                title="Presentation rendering failed",
                message=str(exc),
                hint="Retry with fewer filters or regenerate recommendations.",
                view_mode=request.view_mode,
            )

        return UnifiedRecommendationResponse(
            view=view,
            structured_preference=structured_pref,
            candidate_count=candidate_count,
            recommendation_response=rec_response,
            stage_statuses=stages,
        )

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _error_response(
        stages: list[PipelineStageStatus],
        title: str,
        message: str,
        hint: str,
        view_mode: ViewMode = ViewMode.cards,
        structured_pref: StructuredPreference | None = None,
        candidate_count: int = 0,
        rec_response: RecommendationResponse | None = None,
    ) -> UnifiedRecommendationResponse:
        error_view = RecommendationView(
            view_mode=view_mode,
            headline="Top Restaurant Recommendations",
            comparison_summary="",
            items=[],
            empty_state=None,
            error_state=ErrorState(
                title=title,
                message=message,
                action_hint=hint,
            ),
        )
        return UnifiedRecommendationResponse(
            view=error_view,
            structured_preference=structured_pref,
            candidate_count=candidate_count,
            recommendation_response=rec_response,
            stage_statuses=stages,
        )
