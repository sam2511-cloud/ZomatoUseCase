"use client";

import { useState } from "react";
import PreferenceForm from "./components/PreferenceForm";
import RecommendationCard from "./components/RecommendationCard";
import QuickFilters from "./components/QuickFilters";
import ComparisonBanner from "./components/ComparisonBanner";
import { EmptyState, ErrorState } from "./components/StateCards";
import { fetchRecommendations } from "./lib/api";
import styles from "./page.module.css";

export default function Home() {
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState(null);
  const [basePreferences, setBasePreferences] = useState(null);
  const [filters, setFilters] = useState({
    min_match_score: "",
    max_cost_for_two: "",
    search_text: "",
  });

  // Fetch from the Phase 5.1 gateway API
  const handleFetch = async (preferences, currentFilters = filters) => {
    setLoading(true);
    try {
      const mergedPrefs = {
        ...preferences,
        ...currentFilters,
      };
      const res = await fetchRecommendations(mergedPrefs);
      setResponse(res);
    } catch (err) {
      setResponse({
        view: {
          error_state: {
            title: "Connection Error",
            message: err.message || "Failed to reach the backend gateway.",
            action_hint: "Ensure the backend is running on port 8080 or 8888.",
          },
        },
      });
    } finally {
      setLoading(false);
    }
  };

  const handleFormSubmit = (prefs) => {
    setBasePreferences(prefs);
    handleFetch(prefs, filters);
  };

  const handleFilterChange = (newFilters) => {
    setFilters(newFilters);
    if (basePreferences) {
      handleFetch(basePreferences, newFilters);
    }
  };

  return (
    <main className={styles.main}>
      <div className={styles.container}>
        {/* Left column: Form */}
        <section className={styles.sidebar}>
          <div className={styles.sticky}>
            <PreferenceForm onSubmit={handleFormSubmit} loading={loading} />
          </div>
        </section>

        {/* Right column: Results */}
        <section className={styles.results}>
          {!response && !loading && (
            <div className={styles.welcome}>
              <h2>Ready when you are.</h2>
              <p>Submit your preferences to see AI-powered recommendations.</p>
            </div>
          )}

          {response && response.view && (
            <div className={styles.feed}>
              {/* Controls */}
              <div className={styles.controls}>
                <h2 className={styles.headline}>{response.view.headline}</h2>
                <QuickFilters filters={filters} onChange={handleFilterChange} />
              </div>

              {/* Comparison Summary */}
              {response.view.comparison_summary && (
                <ComparisonBanner summary={response.view.comparison_summary} />
              )}

              {/* Error/Empty states */}
              {response.view.error_state ? (
                <ErrorState data={response.view.error_state} />
              ) : response.view.empty_state ? (
                <EmptyState data={response.view.empty_state} />
              ) : (
                /* Recommendation Cards */
                <div className={styles.grid}>
                  {response.view.items?.map((item, i) => (
                    <RecommendationCard key={item.restaurant_id || item.rank} item={item} index={i} />
                  ))}
                </div>
              )}
            </div>
          )}
        </section>
      </div>
    </main>
  );
}
