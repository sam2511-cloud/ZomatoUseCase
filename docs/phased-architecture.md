# Phased Architecture: AI-Powered Restaurant Recommendation System

This document defines a phase-wise architecture for implementing the Zomato-inspired recommendation system.

## Phase 1: Foundation and Data Layer
**Goal:** Build the base data pipeline and prepare reliable restaurant records.

**Core components:**
- Dataset loader (`Hugging Face -> raw data store`)
- Data cleaning and normalization module
- Feature extraction module (name, location, cuisine, cost, rating, tags)
- Processed dataset store (CSV/DB/table for fast reads)

**Input:** Raw Zomato dataset  
**Output:** Clean, query-ready restaurant dataset

## Phase 2: User Interaction Layer
**Goal:** Collect user preferences in a structured, validated format.

**Core components:**
- Input API or UI form
- Validation module (range checks, required fields, type checks)
- Preference schema mapper (convert UI input into internal query object)

**Input:** User-provided preferences  
**Output:** Structured preference object

## Phase 3: Candidate Retrieval Layer
**Goal:** Reduce the search space to relevant restaurant candidates.

**Core components:**
- Rule-based filtering engine (location, budget, cuisine, rating)
- Scoring pre-filter (optional weighted ranking before LLM)
- Candidate formatter (top N records prepared for prompt context)

**Input:** Structured preferences + processed dataset  
**Output:** Shortlisted candidate restaurants

## Phase 4: LLM Reasoning and Recommendation Layer
**Goal:** Generate personalized recommendations with justifications.

**Core components:**
- Prompt builder (inject user preferences + candidate data)
- LLM connector/service (model invocation and response handling)
- Response parser (extract ranked recommendations and explanations)
- Guardrails (response format checks, hallucination control, fallback rules)

**Input:** Candidate set + prompt template  
**Output:** Ranked recommendations with natural-language reasoning

## Phase 5: Presentation and Experience Layer
**Goal:** Display clear, useful, and actionable recommendation results.

**Core components:**
- Results renderer (cards/table/list)
- Explanation viewer (why each result was selected)
- Optional comparison summary and quick filters
- Error and empty-state handling

**Input:** Ranked recommendations  
**Output:** User-facing recommendation view

## End-to-End Flow (High-Level)
`Data Source -> Data Pipeline -> Processed Store -> User Input -> Filter Engine -> Prompt Builder -> LLM -> Recommendation Formatter -> UI`

## Extended Architecture (Phases 6–12)

After the core pipeline (Phases 1–5), the system is documented across implementation-focused phases for backend modules, APIs, frontend contract, deployment, and end-to-end flow.

## Phase 6: Backend Architecture
**Goal:** Modularize the implemented system by phase under `src/`.

**Core components:**
- `src/zomato_pipeline` (**Phase 1**)
  - dataset ingestion from Hugging Face
  - data cleaning, normalization, deduplication
  - processed data output (`data/processed/restaurants_cleaned.csv`)

- `src/phase2_user_interaction` (**Phase 2**)
  - input schema validation
  - preference normalization and mapping
  - API for validated user preference object

- `src/phase3_candidate_retrieval` (**Phase 3**)
  - rule-based candidate filtering
  - weighted pre-scoring
  - top-N candidate formatting for LLM

- `src/phase4_llm_recommendation` (**Phase 4**)
  - prompt construction from candidates + preferences
  - Groq LLM invocation
  - response parsing + guardrails + fallback handling
  - ranked recommendations with explanations

- `src/phase5_presentation_experience` (**Phase 5**)
  - user-facing view model rendering (`cards/list/table`)
  - comparison summary generation
  - quick filters (`min_match_score`, `max_cost_for_two`, `search_text`)
  - empty-state and error-state payloads

**Input:** Phase 1–5 implementations  
**Output:** Modular backend layout under `src/`

## Phase 7: API Surface by Phase
**Goal:** Expose each pipeline stage through a consistent HTTP API.

**Core components:**

- Phase 2 API:
  - `POST /preferences/validate-and-map`
- Phase 3 API:
  - `POST /candidates/retrieve`
- Phase 4 API:
  - `POST /recommendations/generate`
- Phase 5 API:
  - `POST /presentation/render`

Health endpoints are available for each phase service.

**Input:** HTTP requests per pipeline stage  
**Output:** Phase-scoped REST endpoints and health checks

## Phase 8: Frontend Architecture (Next.js — implemented)
**Goal:** Render Phase 5 output with a stable UI contract.

**Implementation:** Next.js 16 App Router in `src/phase5_3_frontend/` (`app/page.js`, React components, CSS modules). This is the **primary frontend** for the product.

**UI design prompt (Google Stitch + Next.js):** `docs/google-stitch-ui-prompt.md`

**Run locally:**
```bash
cd src/phase5_3_frontend && npm install && npm run dev
```
Set `NEXT_PUBLIC_API_BASE=http://localhost:8888/gateway` in `.env.local`.

**Core components:**
- Primary rendering contract: Phase 5 `RecommendationView`
- **Input to frontend**
  - `RecommendationView` from Phase 5
- **UI composition**
  - Results section: cards/list/table based on `view_mode`
  - Explanation panel: `explanation` per recommendation
  - Comparison summary banner: `comparison_summary`
  - Quick filter controls:
    - minimum match score
    - max budget for two
    - text search
  - UX states:
    - empty state suggestions
    - error state recovery hint

**Input:** `RecommendationView` from Phase 5  
**Output:** User-facing recommendation experience

## Phase 9: Production Deployment (Render + Vercel)
**Goal:** Run the split topology in production — FastAPI on Render, Next.js on Vercel.

**Implementation guide:** `docs/deployment-plan.md`

**Topology:**

```text
Vercel (Next.js)  →  POST /gateway/recommend  →  Render (FastAPI + CSV + Groq)
```

**Backend (Render):**
- Start command: `python run_phase5_2.py` (reads `PORT` from Render)
- Optional Blueprint: `render.yaml`
- Secrets: `GROQ_API_KEY`, `GROQ_MODEL`, `PHASE4_LLM_MODE`
- Data: `data/processed/restaurants_cleaned.csv` bundled in repo

**Frontend (Vercel):**
- Root directory: `src/phase5_3_frontend`
- Env: `NEXT_PUBLIC_API_BASE=https://<render-host>/gateway`

**Input:** Service boundaries from Phases 6–8  
**Output:** Public URLs for API and web UI

## Phase 10: Unified Request Flow (Backend + Frontend)
**Goal:** Describe the full request path from user input to rendered results.

**Core components:**

1. User submits preferences from frontend form.
2. Phase 2 validates and normalizes preference object.
3. Phase 3 retrieves and pre-ranks candidates from processed data.
4. Phase 4 calls Groq and returns ranked recommendations with explanations.
5. Phase 5 transforms recommendation output into UI-ready view payload.
6. Frontend renders results and supports filter-driven refinements.

**Input:** User preferences from frontend form  
**Output:** Rendered recommendation view with optional filter refinements

## Phase 11: Monitoring, Evaluation, and Iteration
**Goal:** Improve quality and reliability over time.

**Core components:**
- Logging and analytics (queries, clicks, selected recommendations)
- Offline evaluation suite (precision@k, relevance score, latency)
- Feedback loop (user ratings on recommendation quality)
- Prompt and filter tuning pipeline

**Input:** Usage logs + feedback data  
**Output:** Continuous model and system improvements
