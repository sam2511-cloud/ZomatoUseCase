# Phase 3 Implementation Guide (Candidate Retrieval Layer)

Phase 3 is implemented in:
- `src/phase3_candidate_retrieval`

This implementation follows `docs/phased-architecture.md` and includes:
- Rule-based filtering engine
- Optional weighted pre-scoring
- Top-N candidate formatter

## Files Added

- `src/phase3_candidate_retrieval/__init__.py`
- `src/phase3_candidate_retrieval/schemas.py`
- `src/phase3_candidate_retrieval/retrieval.py`
- `src/phase3_candidate_retrieval/api.py`
- `run_phase3.py`

## Input and Output

### Input
- `StructuredPreference` from Phase 2
- `top_n` retrieval option (default `20`)
- Processed dataset from Phase 1:
  - `data/processed/restaurants_cleaned.csv`

### Output
- Filtered and pre-ranked candidate list with:
  - restaurant metadata
  - `retrieval_score`
  - score breakdown (`rating_score`, `cuisine_score`, `budget_score`)

## Filtering Logic

Hard filters:
- location match
- minimum rating threshold
- budget range inclusion
- cuisine overlap (at least one preferred cuisine)

## Pre-Scoring Logic

Weighted score:
- rating: `0.5`
- cuisine overlap: `0.3`
- budget proximity: `0.2`

Sorting:
- highest `retrieval_score`
- higher rating
- lower cost

## API Endpoints

- `GET /health`
- `POST /candidates/retrieve`

Request body example:

```json
{
  "preference": {
    "location_raw": "Bangalore",
    "location_normalized": "bengaluru",
    "budget_tier": "medium",
    "budget_range": [701, 1800],
    "cuisine_raw": "Italian, Chinese",
    "cuisine_tokens": ["italian", "chinese"],
    "minimum_rating": 3.5,
    "additional_preferences": ["family-friendly"]
  },
  "options": {
    "top_n": 10
  }
}
```

## Run

1. Ensure Phase 1 output exists:
   - `data/processed/restaurants_cleaned.csv`
2. Start Phase 3 API:
   - `py run_phase3.py`
3. Open docs:
   - `http://localhost:8001/docs`

