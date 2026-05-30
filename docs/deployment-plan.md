# Deployment Plan: Render (Backend) + Vercel (Frontend)

Production topology for DineWise — **Next.js on Vercel** calling **FastAPI on Render**.

```text
User browser
    │
    ▼
Vercel (Next.js)  ──POST /gateway/recommend──►  Render (FastAPI)
    │                                                    │
    │  NEXT_PUBLIC_API_BASE                            │  GROQ_API_KEY
    │  = https://<api>.onrender.com/gateway            │  data/processed/*.csv
    ▼
Static UI + client-side fetch
```

---

## Prerequisites

| Item | Notes |
|------|--------|
| GitHub repo | `sam2511-cloud/ZomatoUseCase` connected to Render and Vercel |
| Groq API key | [console.groq.com](https://console.groq.com) — free tier works for demos |
| Processed dataset | `data/processed/restaurants_cleaned.csv` must stay in the repo (already committed) |
| Accounts | [render.com](https://render.com), [vercel.com](https://vercel.com) (free tiers available) |

---

## Part 1 — Backend on Render

### 1.1 Create the web service

1. Log in to Render → **New** → **Web Service**.
2. Connect the GitHub repository.
3. Use these settings:

| Setting | Value |
|---------|--------|
| **Name** | `zomato-api` (or your choice) |
| **Region** | Closest to your users |
| **Branch** | `main` |
| **Root directory** | *(leave blank — repo root)* |
| **Runtime** | Python 3 |
| **Build command** | `pip install -r requirements.txt` |
| **Start command** | `python run_phase5_2.py` |

Alternatively, import `render.yaml` from the repo root (Blueprint) for the same configuration.

### 1.2 Environment variables (Render dashboard)

| Key | Value | Secret? |
|-----|--------|---------|
| `GROQ_API_KEY` | Your Groq key | Yes |
| `GROQ_MODEL` | `llama-3.1-8b-instant` | No |
| `PHASE4_LLM_MODE` | `groq` | No |
| `PYTHON_VERSION` | `3.11.11` | No (set in `render.yaml` Blueprint) |
| `ALLOWED_ORIGINS` | `*` (default) or your Vercel URL | No (optional CORS lockdown) |

Render sets `PORT` automatically; `run_phase5_2.py` reads it.

Do **not** commit `.env` or API keys to Git.

### 1.3 Verify backend

After deploy, note the service URL, e.g. `https://zomato-api.onrender.com`.

| Check | URL |
|-------|-----|
| Health | `GET https://zomato-api.onrender.com/health` |
| Swagger | `https://zomato-api.onrender.com/docs` |
| Gateway | `POST https://zomato-api.onrender.com/gateway/recommend` |

Example test body:

```json
{
  "location": "banashankari",
  "budget": "medium",
  "cuisine": "north indian",
  "minimum_rating": 4.0,
  "additional_preferences": "",
  "candidate_top_n": 20,
  "recommendation_top_k": 5,
  "view_mode": "cards",
  "filters": {
    "min_match_score": 0,
    "max_cost_for_two": null,
    "search_text": ""
  },
  "include_comparison_summary": true
}
```

### 1.4 Render free-tier notes

- **Cold starts:** Free web services spin down after ~15 minutes of inactivity. First request may take 30–60 seconds.
- **Sleep:** Consider upgrading to a paid instance for always-on demos, or accept cold-start delay.
- **Memory:** The processed CSV loads into memory on first recommendation; free tier (512 MB) is usually sufficient for this dataset size.

### 1.5 CORS

The API already allows all origins in `src/phase5_2_api_surface/api.py`. No extra CORS config is needed for Vercel.

For tighter production security later, set `allow_origins` to your Vercel domain only.

---

## Part 2 — Frontend on Vercel

### 2.1 Import the project

1. Log in to Vercel → **Add New** → **Project**.
2. Import the same GitHub repository.
3. Configure:

| Setting | Value |
|---------|--------|
| **Framework preset** | Next.js |
| **Root directory** | `src/phase5_3_frontend` |
| **Build command** | *(default)* `npm run build` |
| **Output** | *(default — Next.js)* |

### 2.2 Environment variables (Vercel dashboard)

| Key | Value | Environments |
|-----|--------|--------------|
| `NEXT_PUBLIC_API_BASE` | `https://zomato-api.onrender.com/gateway` | Production, Preview, Development |

Replace `zomato-api` with your actual Render service hostname.

**Important:** `NEXT_PUBLIC_*` vars are baked in at **build time**. After changing them, trigger a **redeploy**.

### 2.3 Deploy and verify

1. Deploy the project.
2. Open the Vercel URL (e.g. `https://zomato-use-case.vercel.app`).
3. Submit the preference form and confirm recommendations load.
4. If the first request is slow, wait for Render cold start to finish and retry.

### 2.4 Optional: local preview against production API

In `src/phase5_3_frontend/.env.local`:

```env
NEXT_PUBLIC_API_BASE=https://zomato-api.onrender.com/gateway
```

Run `npm run dev` and test locally against the live backend.

---

## Part 3 — Deployment order

Deploy in this order to avoid a broken frontend pointing at a missing API:

```text
1. Render backend  →  get https://<api>.onrender.com
2. Vercel frontend →  set NEXT_PUBLIC_API_BASE to Render gateway URL
3. Smoke test      →  form submit on Vercel URL
```

---

## Part 4 — Checklist

### Backend (Render)

- [ ] Web service created from repo root
- [ ] `GROQ_API_KEY`, `GROQ_MODEL`, `PHASE4_LLM_MODE` set
- [ ] `/health` returns 200
- [ ] `/gateway/recommend` returns JSON with recommendations

### Frontend (Vercel)

- [ ] Root directory = `src/phase5_3_frontend`
- [ ] `NEXT_PUBLIC_API_BASE` = `https://<render-host>/gateway`
- [ ] Production deploy succeeded
- [ ] Homepage loads; search returns results

### Security

- [ ] No secrets in git
- [ ] Groq key only in Render env vars
- [ ] (Optional) Restrict CORS to Vercel domain

---

## Part 5 — Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| `API error 502/503` on Vercel | Render cold start or crash | Wait 60s; check Render logs |
| `Failed to fetch` / CORS | Wrong API URL or backend down | Verify `NEXT_PUBLIC_API_BASE`; redeploy Vercel after env change |
| `API error 500` | Missing Groq key or CSV | Check Render logs; confirm env vars and `data/processed/` in repo |
| Stale API URL after change | Next.js public env at build time | Redeploy Vercel after updating `NEXT_PUBLIC_API_BASE` |
| Works locally, not on Vercel | `.env.local` not used in prod | Set env in Vercel dashboard |

---

## Part 6 — Files reference

| File | Purpose |
|------|---------|
| `run_phase5_2.py` | Render start command; reads `PORT`, sets repo root cwd |
| `render.yaml` | Render Blueprint (build/start commands, env vars) |
| `.python-version` | Pins Python 3.11.11 for Render |
| `requirements.txt` | API runtime dependencies (lean; no Phase 1 `datasets`) |
| `requirements-dev.txt` | Local dev extras (`datasets` for Phase 1 pipeline) |
| `src/runtime_paths.py` | Resolves `data/processed/` from repo root on Render |
| `src/phase5_2_api_surface/cors.py` | CORS for Vercel browser requests |
| `src/phase5_2_api_surface/api.py` | Unified API + `/health` + `/` |
| `src/phase5_3_frontend/vercel.json` | Vercel project config (Next.js, build commands) |
| `src/phase5_3_frontend/.env.example` | Template for `NEXT_PUBLIC_API_BASE` |
| `src/phase5_3_frontend/app/lib/apiConfig.js` | API base URL helper |
| `src/phase5_3_frontend/app/lib/api.js` | Frontend → `POST ${API_BASE}/recommend` |
| `data/processed/restaurants_cleaned.csv` | Restaurant data (bundled with backend) |

---

## Part 7 — Future improvements (optional)

- **Custom domains:** Add DNS on Vercel and Render.
- **CORS lockdown:** Allow only `https://your-app.vercel.app`.
- **Health monitoring:** Uptime checker pinging `/health` to reduce cold starts (paid Render or external ping).
- **CI:** GitHub Action to run backend smoke test after deploy.
