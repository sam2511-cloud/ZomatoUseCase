"""FastAPI app for Phase 3 candidate retrieval layer."""

from __future__ import annotations

from fastapi import FastAPI

from runtime_paths import processed_csv_path

from .retrieval import CandidateRetrievalEngine
from .schemas import (
    CandidateRetrievalRequest,
    CandidateRetrievalResponse,
)


app = FastAPI(
    title="Zomato Use Case - Phase 3 Candidate Retrieval API",
    version="0.1.0",
)

DEFAULT_PROCESSED_PATH = processed_csv_path()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/candidates/retrieve", response_model=CandidateRetrievalResponse)
def retrieve_candidates(payload: CandidateRetrievalRequest) -> CandidateRetrievalResponse:
    engine = CandidateRetrievalEngine(processed_csv_path=DEFAULT_PROCESSED_PATH)
    return engine.retrieve(
        preference=payload.preference,
        top_n=payload.options.top_n,
    )

