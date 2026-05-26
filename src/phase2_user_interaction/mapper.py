"""Preference mapping utilities for phase 2."""

from __future__ import annotations

from .schemas import BudgetTier, StructuredPreference, UserPreferenceInput


CITY_SYNONYMS = {
    "b'lore": "bengaluru",
    "bangalore": "bengaluru",
    "blr": "bengaluru",
    "bombay": "mumbai",
    "new delhi": "delhi",
}


BUDGET_RANGES = {
    BudgetTier.low: (0, 700),
    BudgetTier.medium: (701, 1800),
    BudgetTier.high: (1801, 100000),
}


def _normalize_location(location: str) -> str:
    normalized = location.strip().lower()
    return CITY_SYNONYMS.get(normalized, normalized)


def _tokenize_cuisine(cuisine: str) -> list[str]:
    text = cuisine.lower()
    for token in [",", "/", "|", ";", "&"]:
        text = text.replace(token, ",")
    return sorted({part.strip() for part in text.split(",") if part.strip()})


def _parse_additional_preferences(raw: str) -> list[str]:
    if not raw:
        return []
    lowered = raw.lower()
    for token in [",", "/", "|", ";"]:
        lowered = lowered.replace(token, ",")
    return [part.strip() for part in lowered.split(",") if part.strip()]


def map_to_structured_preference(user_input: UserPreferenceInput) -> StructuredPreference:
    """Convert UI/API input schema to internal normalized schema."""
    return StructuredPreference(
        location_raw=user_input.location,
        location_normalized=_normalize_location(user_input.location),
        budget_tier=user_input.budget,
        budget_range=BUDGET_RANGES[user_input.budget],
        cuisine_raw=user_input.cuisine,
        cuisine_tokens=_tokenize_cuisine(user_input.cuisine),
        minimum_rating=user_input.minimum_rating,
        additional_preferences=_parse_additional_preferences(
            user_input.additional_preferences or ""
        ),
    )

