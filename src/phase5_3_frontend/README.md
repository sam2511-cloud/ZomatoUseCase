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

1. **New Project** → import the GitHub repo.
2. Set **Root directory** to `src/phase5_3_frontend`.
3. Framework preset: **Next.js** (see `vercel.json`).
4. Add environment variable (Production, Preview, Development):

   ```env
   NEXT_PUBLIC_API_BASE=https://<your-render-app>.onrender.com/gateway
   ```

5. Deploy. Redeploy after changing `NEXT_PUBLIC_*` variables (they are baked in at build time).

| Setting | Value |
|---------|--------|
| Root directory | `src/phase5_3_frontend` |
| Build | `npm run build` (default) |
| Env var | `NEXT_PUBLIC_API_BASE` |

Copy `.env.example` to `.env.local` for local dev.

Full guide: [docs/deployment-plan.md](../../docs/deployment-plan.md)

## Structure

| Path | Purpose |
|------|---------|
| `app/page.js` | Home + results |
| `app/components/` | UI components |
| `app/lib/api.js` | Calls `POST /gateway/recommend` |
