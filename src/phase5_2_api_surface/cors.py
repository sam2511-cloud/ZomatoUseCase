"""CORS settings for production (Render) and local development."""

from __future__ import annotations

import os


def cors_allow_origins() -> list[str]:
    raw = os.getenv("ALLOWED_ORIGINS", "*").strip()
    if not raw or raw == "*":
        return ["*"]
    return [origin.strip() for origin in raw.split(",") if origin.strip()]


def cors_allow_credentials() -> bool:
    # Browsers reject credentials with allow_origins=["*"].
    return cors_allow_origins() != ["*"]
