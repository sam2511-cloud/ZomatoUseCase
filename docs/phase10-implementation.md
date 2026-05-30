# Phase 10 Implementation Guide (Streamlit Deployment Layer)

Phase 10 is implemented at the repository root:
- `streamlit_app.py` — Streamlit entry point (DineWise UI)
- `src/phase10_streamlit/` — image helpers and package marker
- `.streamlit/config.toml` — theme and server settings

This follows `docs/phased-architecture.md` Phase 10.

## Features

- Sidebar preference form (location, budget, cuisine, rating, extras)
- In-process pipeline via `PipelineOrchestrator` (Phases 2–5)
- Optional remote API mode via `API_BASE_URL` environment variable
- Results cards/list with match score, rating, explanations
- Quick filters (match score, max cost, search)
- Comparison summary, empty/error states
- Cached dataset load and orchestrator singleton
- Unique food-only images per restaurant card

## Run locally

From the repository root:

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

Open http://localhost:8501

### Environment variables (local)

Create `src/.env` or export:

```
GROQ_API_KEY=your_groq_key
GROQ_MODEL=llama-3.1-8b-instant
PHASE4_LLM_MODE=groq
```

Without `GROQ_API_KEY`, Phase 4 falls back to deterministic local recommendations.

### Remote API mode (optional)

If FastAPI is running separately (e.g. `py run_phase5_2.py`):

```
API_BASE_URL=http://localhost:8888/gateway
```

## Deploy on Streamlit Community Cloud

1. Push repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. New app → select repo → **Main file path:** `streamlit_app.py`
4. Add secrets (Settings → Secrets):

```toml
GROQ_API_KEY = "your-key"
GROQ_MODEL = "llama-3.1-8b-instant"
PHASE4_LLM_MODE = "groq"
```

5. Deploy — ensure `data/processed/restaurants_cleaned.csv` is committed

## Files

| File | Purpose |
|------|---------|
| `streamlit_app.py` | Main UI and pipeline orchestration |
| `src/phase10_streamlit/images.py` | Food-only image assignment |
| `.streamlit/config.toml` | DineWise theme |
