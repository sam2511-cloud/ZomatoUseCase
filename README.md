# Zomato Use Case — AI Restaurant Recommendations

AI-powered restaurant recommendations: FastAPI backend + Next.js frontend.

## Stack

| Layer | Technology | Deploy target |
|-------|------------|---------------|
| **Frontend** | Next.js 16 (App Router) | [Vercel](https://vercel.com) |
| **Backend API** | Python, FastAPI | [Render](https://render.com) |

## Local development

### Backend

```bash
pip install -r requirements.txt
py run_phase5_2.py
```

API: http://localhost:8888 — gateway: http://localhost:8888/gateway

### Frontend

```bash
cd src/phase5_3_frontend
npm install
```

Create `.env.local`:

```env
NEXT_PUBLIC_API_BASE=http://localhost:8888/gateway
```

```bash
npm run dev
```

Open http://localhost:3000

## Production deployment

See **[docs/deployment-plan.md](docs/deployment-plan.md)** for step-by-step Render + Vercel setup.

Quick summary:

1. **Render** — deploy repo root; start command `python run_phase5_2.py`; set `GROQ_API_KEY`.
2. **Vercel** — root directory `src/phase5_3_frontend`; set `NEXT_PUBLIC_API_BASE=https://<your-render-app>.onrender.com/gateway`.

Optional: use `render.yaml` as a Render Blueprint.

## Project layout

```
src/phase5_3_frontend/   ← Next.js frontend
run_phase5_2.py          ← FastAPI entry (Render)
render.yaml              ← Render Blueprint
data/processed/          ← Restaurant dataset (CSV)
docs/deployment-plan.md  ← Full deploy guide
```
