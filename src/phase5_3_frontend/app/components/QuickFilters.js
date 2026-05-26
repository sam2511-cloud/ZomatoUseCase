"use client";
import styles from "./QuickFilters.module.css";

export default function QuickFilters({ filters, onChange }) {
  const update = (field) => (e) =>
    onChange({ ...filters, [field]: e.target.value });

  return (
    <div className={styles.bar} id="quick-filters">
      <div className={styles.item}>
        <label className={styles.label} htmlFor="filter-score">Min Match</label>
        <input
          id="filter-score"
          type="number"
          min="0" max="100" step="5"
          className={`form-input ${styles.input}`}
          placeholder="0%"
          value={filters.min_match_score || ""}
          onChange={(e) =>
            onChange({ ...filters, min_match_score: e.target.value })
          }
        />
      </div>

      <div className={styles.item}>
        <label className={styles.label} htmlFor="filter-budget">Max Budget</label>
        <input
          id="filter-budget"
          type="number"
          min="0" step="100"
          className={`form-input ${styles.input}`}
          placeholder="₹ Any"
          value={filters.max_cost_for_two || ""}
          onChange={(e) =>
            onChange({ ...filters, max_cost_for_two: e.target.value })
          }
        />
      </div>

      <div className={styles.item + " " + styles.searchItem}>
        <label className={styles.label} htmlFor="filter-search">Search</label>
        <input
          id="filter-search"
          type="text"
          className={`form-input ${styles.input}`}
          placeholder="🔍 Restaurant name…"
          value={filters.search_text || ""}
          onChange={update("search_text")}
        />
      </div>
    </div>
  );
}
