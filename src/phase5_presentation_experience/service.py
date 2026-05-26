"""Service for Phase 5 presentation formatting and UX states."""

from __future__ import annotations

from .schemas import (
    EmptyState,
    ErrorState,
    PresentationRequest,
    RecommendationCard,
    RecommendationView,
)


class PresentationService:
    """Transforms Phase 4 output into a user-facing view representation."""

    @staticmethod
    def _matches_filters(item: RecommendationCard, request: PresentationRequest) -> bool:
        filters = request.filters
        if item.match_score < filters.min_match_score:
            return False
        if filters.max_cost_for_two is not None and item.estimated_cost_for_two > filters.max_cost_for_two:
            return False
        if filters.search_text.strip():
            query = filters.search_text.lower().strip()
            if query not in item.title.lower() and query not in item.subtitle.lower():
                return False
        return True

    @staticmethod
    def _build_items(request: PresentationRequest) -> list[RecommendationCard]:
        cards: list[RecommendationCard] = []
        for rec in request.recommendation_response.recommendations:
            cards.append(
                RecommendationCard(
                    rank=rec.rank,
                    title=rec.restaurant_name,
                    subtitle=f"Recommended #{rec.rank}",
                    rating=rec.rating,
                    estimated_cost_for_two=rec.cost_for_two,
                    match_score=rec.match_score,
                    explanation=rec.explanation,
                )
            )
        return [item for item in cards if PresentationService._matches_filters(item, request)]

    @staticmethod
    def _build_comparison_summary(items: list[RecommendationCard]) -> str:
        if not items:
            return ""
        highest_rated = max(items, key=lambda i: i.rating)
        lowest_cost = min(items, key=lambda i: i.estimated_cost_for_two)
        best_match = max(items, key=lambda i: i.match_score)
        return (
            f"Best match: {best_match.title} ({best_match.match_score:.2f}). "
            f"Highest rating: {highest_rated.title} ({highest_rated.rating:.1f}). "
            f"Most budget-friendly: {lowest_cost.title} ({lowest_cost.estimated_cost_for_two:.0f} for two)."
        )

    def build_view(self, request: PresentationRequest) -> RecommendationView:
        try:
            items = self._build_items(request)
            if not items:
                empty = EmptyState(
                    title="No recommendations match your current filters",
                    message=(
                        "Try relaxing minimum match score, increasing budget, "
                        "or removing search text."
                    ),
                    suggestions=[
                        "Set min_match_score to 0.0",
                        "Increase max_cost_for_two",
                        "Clear search_text",
                    ],
                )
                return RecommendationView(
                    view_mode=request.view_mode,
                    headline="Top Restaurant Recommendations",
                    comparison_summary="",
                    items=[],
                    empty_state=empty,
                    error_state=None,
                )

            summary = (
                self._build_comparison_summary(items)
                if request.include_comparison_summary
                else ""
            )

            return RecommendationView(
                view_mode=request.view_mode,
                headline="Top Restaurant Recommendations",
                comparison_summary=summary,
                items=items,
                empty_state=None,
                error_state=None,
            )
        except Exception:
            error = ErrorState(
                title="Unable to render recommendations",
                message="An unexpected error occurred while preparing the user-facing view.",
                action_hint="Retry with fewer filters or regenerate recommendations.",
            )
            return RecommendationView(
                view_mode=request.view_mode,
                headline="Top Restaurant Recommendations",
                comparison_summary="",
                items=[],
                empty_state=None,
                error_state=error,
            )

