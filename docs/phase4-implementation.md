# Phase 4 Implementation Guide (LLM Reasoning and Recommendation Layer)

Phase 4 is implemented in:
- `src/phase4_llm_recommendation`

This implementation follows `docs/phased-architecture.md` and includes:
- Prompt builder
- LLM connector/service abstraction
- Response parser
- Guardrails with fallback behavior

## Files Added

- `src/phase4_llm_recommendation/__init__.py`
- `src/phase4_llm_recommendation/schemas.py`
- `src/phase4_llm_recommendation/prompt_builder.py`
- `src/phase4_llm_recommendation/connector.py`
- `src/phase4_llm_recommendation/parser.py`
- `src/phase4_llm_recommendation/guardrails.py`
- `src/phase4_llm_recommendation/service.py`
- `src/phase4_llm_recommendation/api.py`
- `run_phase4.py`

## Phase 4 Responsibilities Implemented

### 1) Prompt Builder
- Converts preference + candidate set into a structured prompt.
- Includes strict constraints:
  - only provided candidates
  - no hallucinated fields
  - exact `top_k` recommendations

### 2) LLM Connector (Groq)
- `LLMConnector` abstraction for model invocation.
- Uses Groq Chat Completions by default (`PHASE4_LLM_MODE=groq`).
- Model is configurable via `GROQ_MODEL` (default: `llama-3.1-8b-instant`).
- API key is loaded from `GROQ_API_KEY` (supports `.env` through `python-dotenv`).
- If Groq is unavailable or errors out, it falls back to deterministic local generation.

### 3) Response Parser
- Validates that output is JSON object.
- Ensures `recommendations` list exists.
- Adds default summary if missing.

### 4) Guardrails
- Rejects unknown/duplicate restaurant IDs.
- Ensures non-empty explanation; auto-generates fallback explanation if needed.
- Normalizes and bounds `match_score` to `[0, 1]`.
- Backfills missing recommendations using deterministic fallback ranking.

## API Endpoints

- `GET /health`
- `POST /recommendations/generate`

Request body:
- `preference` (Phase 2 structured preference)
- `candidates` (Phase 3 shortlisted candidates)
- `top_k` (default 5)

Response:
- `used_fallback`
- `summary`
- `recommendations` with rank, explanation, and match score

## Run

1. Add environment variables in `.env`:
   - `GROQ_API_KEY=your_api_key`
   - `GROQ_MODEL=llama-3.1-8b-instant` (optional)
   - `PHASE4_LLM_MODE=groq` (optional, default is groq)
2. Install/update dependencies:
   - `py -m pip install -r requirements.txt`
3. Start API:
   - `py run_phase4.py`
4. Open docs:
   - `http://localhost:8002/docs`

