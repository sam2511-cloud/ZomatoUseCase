"""Schemas for Phase 5.2 API surface registry."""

from __future__ import annotations

from pydantic import BaseModel


class EndpointInfo(BaseModel):
    """Describes a single API endpoint."""

    method: str
    path: str
    phase: str
    summary: str


class APIRegistry(BaseModel):
    """Complete registry of all API endpoints across every phase."""

    total_endpoints: int
    endpoints: list[EndpointInfo]


class PhaseHealthStatus(BaseModel):
    """Health status of a single phase service."""

    phase: str
    status: str
    port: int
    base_url: str


class APISurfaceHealth(BaseModel):
    """Aggregated health of the entire API surface."""

    gateway_status: str
    phases: list[PhaseHealthStatus]
