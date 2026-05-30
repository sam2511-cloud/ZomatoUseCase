/**
 * API base URL for the Render-hosted FastAPI gateway.
 * Set NEXT_PUBLIC_API_BASE in Vercel (Production / Preview / Development).
 */
export function getApiBase() {
  const raw =
    process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8888/gateway";
  return raw.replace(/\/$/, "");
}

/** Render free tier cold starts can take up to ~60s. */
export const API_REQUEST_TIMEOUT_MS = 120_000;
