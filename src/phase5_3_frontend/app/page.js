"use client";
import { useMemo, useState } from "react";
import PreferenceForm from "./components/PreferenceForm";
import RecommendationCard from "./components/RecommendationCard";
import RecommendationList from "./components/RecommendationList";
import QuickFilters from "./components/QuickFilters";
import ComparisonBanner from "./components/ComparisonBanner";
import SiteHeader from "./components/SiteHeader";
import SiteFooter from "./components/SiteFooter";
import { EmptyState, ErrorState } from "./components/StateCards";
import { fetchRecommendations, formatApiError, getApiErrorHint } from "./lib/api";
import { buildRestaurantImageMap } from "./lib/restaurantImages";
import styles from "./page.module.css";

export default function Home() {
  const [loading, setLoading] = useState(false);
  const [response, setResponse] = useState(null);
  const [basePreferences, setBasePreferences] = useState(null);
  const [viewMode, setViewMode] = useState("cards");
  const [filters, setFilters] = useState({
    min_match_score: "0",
    max_cost_for_two: "",
    search_text: "",
  });

  const handleFetch = async (preferences, currentFilters = filters, modeOverride) => {
    const mode = modeOverride ?? viewMode;
    setLoading(true);
    try {
      const mergedPrefs = {
        ...preferences,
        ...currentFilters,
        view_mode: mode,
      };
      const res = await fetchRecommendations(mergedPrefs);
      setResponse(res);
    } catch (err) {
      setResponse({
        view: {
          error_state: {
            title: "Connection Error",
            message: formatApiError(err),
            action_hint: getApiErrorHint(err),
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

  const handleViewModeChange = (mode) => {
    if (mode === viewMode) return;
    setViewMode(mode);
    if (basePreferences) {
      handleFetch(basePreferences, filters, mode);
    }
  };

  const handleBack = () => {
    setResponse(null);
    setBasePreferences(null);
  };

  const view = response?.view;
  const effectiveViewMode = view?.view_mode || viewMode;
  const showCards =
    effectiveViewMode === "cards" || effectiveViewMode === "table";
  const imageMap = useMemo(
    () => buildRestaurantImageMap(view?.items ?? []),
    [view?.items]
  );

  return (
    <>
      <SiteHeader showBack={!!response} onBack={handleBack} />
      <main className={response ? styles.main : styles.homeMain}>
        <div className={response ? styles.inner : styles.homeInner}>
          {!response && (
            <section className={styles.homeHero}>
              <div className={styles.homeHeroBg} aria-hidden />
              <div className={styles.hero}>
                <div className={styles.heroCard}>
                  <PreferenceForm onSubmit={handleFormSubmit} loading={loading} />
                </div>
                {loading && (
                  <div className={styles.firstLoadOverlay}>
                    <div className={styles.spinnerLarge} aria-hidden />
                    <p className={styles.loadingTitle}>
                      Finding the best matches for you…
                    </p>
                    <p className={styles.loadingSub}>
                      First request after idle may take up to a minute while the
                      API wakes up.
                    </p>
                    {basePreferences && (
                      <p className={styles.loadingSub}>
                        {basePreferences.location}
                        {basePreferences.cuisine
                          ? ` · ${basePreferences.cuisine}`
                          : ""}
                        {basePreferences.budget
                          ? ` · ${basePreferences.budget} budget`
                          : ""}
                      </p>
                    )}
                  </div>
                )}
              </div>
            </section>
          )}

          {response && view && (
            <section
              className={`${styles.feed} ${loading ? styles.feedLoading : ""}`}
            >
              <div className={styles.headRow}>
                <div className={styles.headText}>
                  <h1 className={styles.headline}>{view.headline}</h1>
                  <p className={styles.subhead}>
                    Curated by DineWise AI based on your preferences
                  </p>
                </div>
                <div
                  className={styles.viewToggle}
                  role="group"
                  aria-label="Result layout"
                >
                  <button
                    type="button"
                    className={
                      effectiveViewMode === "cards"
                        ? styles.toggleActive
                        : styles.toggleBtn
                    }
                    onClick={() => handleViewModeChange("cards")}
                  >
                    <span aria-hidden>▦</span> Cards
                  </button>
                  <button
                    type="button"
                    className={
                      effectiveViewMode === "list"
                        ? styles.toggleActive
                        : styles.toggleBtn
                    }
                    onClick={() => handleViewModeChange("list")}
                  >
                    <span aria-hidden>☰</span> List
                  </button>
                </div>
              </div>

              {view.comparison_summary && (
                <ComparisonBanner summary={view.comparison_summary} />
              )}

              <QuickFilters filters={filters} onChange={handleFilterChange} />

              {view.error_state ? (
                <ErrorState data={view.error_state} />
              ) : view.empty_state ? (
                <EmptyState data={view.empty_state} />
              ) : showCards ? (
                <div className={styles.grid}>
                  {view.items?.map((item, i) => (
                    <RecommendationCard
                      key={item.rank}
                      item={item}
                      index={i}
                      imageUrl={imageMap.get(item.rank)}
                    />
                  ))}
                </div>
              ) : (
                <RecommendationList items={view.items} imageMap={imageMap} />
              )}
            </section>
          )}
        </div>
      </main>
      <SiteFooter />
    </>
  );
}
