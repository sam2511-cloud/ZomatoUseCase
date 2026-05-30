const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8080";

function numOrNull(v) {
  if (v === "" || v === null || v === undefined) return null;
  const n = parseFloat(v);
  return Number.isFinite(n) ? n : null;
}

function clamp01(n) {
  if (!Number.isFinite(n)) return 0;
  return Math.min(1, Math.max(0, n));
}

/**
 * Call the Phase 5.1 unified gateway POST /recommend endpoint.
 * Returns the UnifiedRecommendationResponse payload.
 */
export async function fetchRecommendations(preferences) {
  const minRaw = preferences.min_match_score;
  const minParsed =
    typeof minRaw === "string" && minRaw.includes("%")
      ? parseFloat(minRaw) / 100
      : parseFloat(minRaw);
  const min_match_score = clamp01(Number.isFinite(minParsed) ? minParsed : 0);

  const res = await fetch(`${API_BASE}/recommend`, {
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
  });

  if (!res.ok) {
    const text = await res.text();
    throw new Error(`API error ${res.status}: ${text}`);
  }

  return res.json();
}
