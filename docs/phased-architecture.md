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

After the core pipeline (Phases 1–5), the system is documented across implementation-focused phases for backend modules, APIs, frontend contract, deployment, Streamlit hosting, and end-to-end flow.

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

## Phase 8: Frontend Architecture (Current/Expected)
**Goal:** Render Phase 5 output with a stable UI contract.

**UI design prompt (Google Stitch + Next.js):** `docs/google-stitch-ui-prompt.md`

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

## Phase 9: Recommended Deployment Topology
**Goal:** Define how batch data jobs, APIs, frontend, and secrets run in production.

**Core components:**

- **Data job layer**
  - Run Phase 1 as batch/offline refresh job
- **Application API layer**
  - Deploy Phase 2 to Phase 5 as API services (or unify behind one gateway)
- **Frontend layer**
  - Web client consumes final rendered payload from Phase 5
- **Config/Secrets**
  - Groq credentials via environment variables (`GROQ_API_KEY`, `GROQ_MODEL`)

**Input:** Service boundaries from Phases 6–8  
**Output:** Deployment layout for data, API, frontend, and config layers

## Phase 10: Streamlit Deployment Layer
**Goal:** Ship a lightweight, free-hosted deployment of the recommendation system using Streamlit.

**Why Streamlit:** Provides a Python-native UI with minimal frontend code, making it suitable for demos, internal tools, and quick production deployment on [Streamlit Community Cloud](https://streamlit.io/cloud) (free tier).

**Core components:**

- **Streamlit app entry point** (`streamlit_app.py` or `app/streamlit_app.py`)
  - Preference form (location, budget, cuisine, minimum rating, additional preferences)
  - Submit action that invokes the unified gateway or in-process pipeline (Phases 2–5)
  - Results section with recommendation cards, match scores, ratings, and explanations
  - Optional quick filters (match score, max cost, search text)
  - Loading spinner and error/empty-state messages

- **Pipeline integration (choose one)**
  - **In-process (recommended for Streamlit Cloud):** Import `phase5_1_backend_architecture.service` and call `UnifiedRecommendationService.recommend()` directly from the Streamlit script — no separate API server required
  - **Remote API:** Call the Phase 5.2 gateway (`POST /gateway/recommend`) via `requests` if the FastAPI backend is deployed separately (e.g. on Render)

- **Data and dependencies**
  - Bundle `data/processed/restaurants_cleaned.csv` in the repo (raw dataset remains gitignored)
  - Extend `requirements.txt` with `streamlit` (and `requests` if using remote API mode)
  - Set `PYTHONPATH=src` so phase modules resolve correctly

- **Streamlit Community Cloud configuration**
  - Connect GitHub repo: `sam2511-cloud/ZomatoUseCase`
  - Main file path: `streamlit_app.py`
  - Python version: 3.10+
  - Secrets (Settings → Secrets, TOML format):
    ```toml
    GROQ_API_KEY = "your-key"
    GROQ_MODEL = "llama-3.1-8b-instant"
    PHASE4_LLM_MODE = "groq"
    ```
  - Optional: `API_BASE_URL` if frontend calls a remote FastAPI gateway instead of in-process pipeline

- **UI layout (Streamlit primitives)**
  - `st.set_page_config(page_title="DineWise", layout="wide")`
  - Sidebar: preference inputs and "Get recommendations" button
  - Main area: headline, comparison summary, filter controls, result cards in columns
  - `st.image()` for food thumbnails; `st.metric()` for match score and rating

- **Caching**
  - `@st.cache_data` on processed dataset load (Phase 3 retrieval reads CSV once per session)
  - `@st.cache_resource` on service singleton (`UnifiedRecommendationService`) to avoid re-initializing pipeline objects on every rerun

**Deployment topology (Streamlit path):**

```text
GitHub repo
  └── Streamlit Community Cloud (free)
        ├── streamlit_app.py          # UI + pipeline orchestration
        ├── src/                      # Phases 2–5 modules
        ├── data/processed/           # restaurants_cleaned.csv
        └── secrets: GROQ_API_KEY, GROQ_MODEL
```

**Input:** Phases 1–5 implementations + Groq credentials  
**Output:** Public Streamlit URL serving the full recommendation flow without a separate Next.js or FastAPI host

**Relationship to Phase 9:** Phase 9 describes the split topology (Next.js + FastAPI). Phase 10 is an alternative, single-app deployment path ideal for demos and free hosting when a dedicated frontend/backend split is not required.

## Phase 11: Unified Request Flow (Backend + Frontend)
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

## Phase 12: Monitoring, Evaluation, and Iteration
**Goal:** Improve quality and reliability over time.

**Core components:**
- Logging and analytics (queries, clicks, selected recommendations)
- Offline evaluation suite (precision@k, relevance score, latency)
- Feedback loop (user ratings on recommendation quality)
- Prompt and filter tuning pipeline

**Input:** Usage logs + feedback data  
**Output:** Continuous model and system improvements
