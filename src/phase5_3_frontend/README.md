# DineWise Frontend (Next.js)

Next.js 16 App Router UI for the Zomato Use Case project.

## Prerequisites

- Node.js 18+
- Backend running locally (`py run_phase5_2.py`) or deployed on Render

## Setup

```bash
npm install
```

Create `.env.local`:

```env
NEXT_PUBLIC_API_BASE=http://localhost:8888/gateway
```

For production API:

```env
NEXT_PUBLIC_API_BASE=https://your-api.onrender.com/gateway
```

## Development

```bash
npm run dev
```

Open [http://localhost:3000](http://localhost:3000).

## Production build

```bash
npm run build
npm start
```

## Deploy on Vercel

| Setting | Value |
|---------|--------|
| Root directory | `src/phase5_3_frontend` |
| Framework | Next.js |
| Env var | `NEXT_PUBLIC_API_BASE=https://<render-host>/gateway` |

Full guide: [docs/deployment-plan.md](../../docs/deployment-plan.md)

## Structure

| Path | Purpose |
|------|---------|
| `app/page.js` | Home + results |
| `app/components/` | UI components |
| `app/lib/api.js` | Calls `POST /gateway/recommend` |
