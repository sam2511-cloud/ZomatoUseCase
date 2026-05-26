"""Live Phase 4 test: Bellandur, ~2000 budget, 4.0+ rating, top 5."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
sys.path.insert(0, str(SRC))

from dotenv import load_dotenv

load_dotenv(ROOT / "src" / ".env")

from phase2_user_interaction.mapper import map_to_structured_preference
from phase2_user_interaction.schemas import BudgetTier, UserPreferenceInput
from phase3_candidate_retrieval.retrieval import CandidateRetrievalEngine
from phase4_llm_recommendation.schemas import CandidateInput, RecommendationRequest
from phase4_llm_recommendation.service import RecommendationService

PROCESSED_CSV = ROOT / "data" / "processed" / "restaurants_cleaned.csv"


def main() -> None:
    # Budget ₹2000: API uses tiers — medium (701–1800) best matches most
    # Bellandur listings near that spend; high (1801+) leaves very few rows.
    user_input = UserPreferenceInput(
        location="Bellandur",
        budget=BudgetTier.medium,
        cuisine="North Indian, Chinese, Continental",
        minimum_rating=4.0,
        additional_preferences="target spend around 2000 for two",
    )

    preference = map_to_structured_preference(user_input)
    print("=== Phase 2: Structured preference ===")
    print(f"  location_normalized: {preference.location_normalized}")
    print(f"  budget_tier: {preference.budget_tier.value}")
    print(f"  budget_range: {preference.budget_range}")
    print(f"  cuisine_tokens: {preference.cuisine_tokens}")
    print(f"  minimum_rating: {preference.minimum_rating}")
    print()

    engine = CandidateRetrievalEngine(processed_csv_path=PROCESSED_CSV)
    retrieval = engine.retrieve(preference=preference, top_n=20)
    print("=== Phase 3: Candidates (top 20 for LLM) ===")
    print(
        f"  total={retrieval.total_records}, filtered={retrieval.filtered_records}, "
        f"returned={retrieval.returned_records}"
    )
    if not retrieval.candidates:
        print("  No candidates — cannot run Phase 4.")
        sys.exit(1)
    for c in retrieval.candidates[:5]:
        print(
            f"  - {c.restaurant_name} | rating={c.rating} | "
            f"cost={c.cost_for_two:.0f} | score={c.retrieval_score}"
        )
    print("  ...")
    print()

    candidates = [
        CandidateInput(
            restaurant_id=c.restaurant_id,
            restaurant_name=c.restaurant_name,
            location=c.location,
            cuisines=c.cuisines,
            rating=c.rating,
            cost_for_two=c.cost_for_two,
            retrieval_score=c.retrieval_score,
        )
        for c in retrieval.candidates
    ]

    service = RecommendationService()
    request = RecommendationRequest(
        preference=preference,
        candidates=candidates,
        top_k=5,
    )
    print("=== Phase 4: LLM recommendations (top 5) ===")
    response = service.generate(request)
    print(f"  used_fallback: {response.used_fallback}")
    print(f"  summary: {response.summary}")
    print()
    for item in response.recommendations:
        print(f"  #{item.rank} {item.restaurant_name}")
        print(f"     rating={item.rating} | cost_for_two={item.cost_for_two:.0f} | match={item.match_score:.2%}")
        print(f"     {item.explanation}".encode("ascii", errors="replace").decode())
        print()

    out = ROOT / "data" / "test_outputs" / "phase4_bellandur_live.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(response.model_dump_json(indent=2), encoding="utf-8")
    print(f"Saved JSON: {out}")


if __name__ == "__main__":
    main()
