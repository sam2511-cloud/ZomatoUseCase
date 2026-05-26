"""Validation helpers for phase 2 preference inputs."""

from __future__ import annotations

from .schemas import UserPreferenceInput


def validate_preference_input(payload: dict) -> UserPreferenceInput:
    """Validate incoming request payload against the phase 2 schema."""
    return UserPreferenceInput.model_validate(payload)

