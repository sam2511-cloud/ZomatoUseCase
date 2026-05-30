import { API_REQUEST_TIMEOUT_MS, getApiBase } from "./apiConfig";

function numOrNull(v) {
  if (v === "" || v === null || v === undefined) return null;
  const n = parseFloat(v);
  return Number.isFinite(n) ? n : null;
}

function clamp01(n) {
  if (!Number.isFinite(n)) return 0;
  return Math.min(1, Math.max(0, n));
}

function isAbortError(err) {
  return err?.name === "AbortError";
}

function isNetworkError(err) {
  return (
    err instanceof TypeError &&
    (err.message === "Failed to fetch" || err.message.includes("NetworkError"))
  );
}

/**
 * User-facing message for API failures (local dev + Vercel → Render).
 */
export function formatApiError(err) {
  if (isAbortError(err)) {
    return "The request timed out. The backend may be waking up — please try again in a minute.";
  }
  if (isNetworkError(err)) {
    return "Could not reach the recommendation API. Check your connection or try again shortly.";
  }
  if (err?.message) {
    if (/API error 502|API error 503|API error 504/.test(err.message)) {
      return "The backend is temporarily unavailable (cold start or overload). Wait a moment and retry.";
    }
    return err.message;
  }
  return "Something went wrong while fetching recommendations.";
}

/**
 * Recovery hint shown in the error state card.
 */
export function getApiErrorHint(err) {
  if (isAbortError(err) || /502|503|504/.test(err?.message || "")) {
    return "Render free-tier services sleep after inactivity. The first request can take up to a minute.";
  }
  if (process.env.NODE_ENV === "development") {
    return "Run the API locally (py run_phase5_2.py) or set NEXT_PUBLIC_API_BASE in .env.local to your Render gateway URL.";
  }
  return "Confirm NEXT_PUBLIC_API_BASE is set in Vercel to https://<your-render-app>.onrender.com/gateway and redeploy after changes.";
}

/**
 * Call the Phase 5.1 unified gateway POST /recommend endpoint.
 * Returns the UnifiedRecommendationResponse payload.
 */
export async function fetchRecommendations(preferences) {
  const apiBase = getApiBase();
  const minRaw = preferences.min_match_score;
  const minParsed =
    typeof minRaw === "string" && minRaw.includes("%")
      ? parseFloat(minRaw) / 100
      : parseFloat(minRaw);
  const min_match_score = clamp01(Number.isFinite(minParsed) ? minParsed : 0);

  const controller = new AbortController();
  const timeoutId = setTimeout(
    () => controller.abort(),
    API_REQUEST_TIMEOUT_MS
  );

  try {
    const res = await fetch(`${apiBase}/recommend`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        location: preferences.location,
        budget: preferences.budget,
        cuisine: preferences.cuisine,
        minimum_rating: parseFloat(preferences.minimum_rating),
        additional_preferences: preferences.additional_preferences || "",
        candidate_top_n: 20,
        recommendation_top_k: 5,
        view_mode: preferences.view_mode || "cards",
        filters: {
          min_match_score,
          max_cost_for_two: numOrNull(preferences.max_cost_for_two),
          search_text: preferences.search_text || "",
        },
        include_comparison_summary: true,
      }),
      signal: controller.signal,
    });

    if (!res.ok) {
      const text = await res.text();
      throw new Error(`API error ${res.status}: ${text}`);
    }

    return res.json();
  } finally {
    clearTimeout(timeoutId);
  }
}
