"use client";
import styles from "./QuickFilters.module.css";

const MATCH_OPTIONS = [
  { value: "0", label: "Any match" },
  { value: "0.5", label: "Good (50%+)" },
  { value: "0.65", label: "Strong (65%+)" },
  { value: "0.8", label: "High Match (80%+)" },
];

export default function QuickFilters({ filters, onChange }) {
  const scoreVal =
    filters.min_match_score === "" || filters.min_match_score === undefined
      ? "0"
      : String(filters.min_match_score);

  return (
    <div className={styles.bar} id="quick-filters">
      <div className={styles.item}>
        <label className={styles.label} htmlFor="filter-score">
          Match Score
        </label>
        <select
          id="filter-score"
          className={`form-select ${styles.input}`}
          value={MATCH_OPTIONS.some((o) => o.value === scoreVal) ? scoreVal : "0"}
          onChange={(e) =>
            onChange({ ...filters, min_match_score: e.target.value })
          }
        >
          {MATCH_OPTIONS.map((o) => (
            <option key={o.value} value={o.value}>
              {o.label}
            </option>
          ))}
        </select>
      </div>

      <div className={styles.item}>
        <label className={styles.label} htmlFor="filter-budget">
          Max ₹ for two
        </label>
        <input
          id="filter-budget"
          type="number"
          min="0"
          step="100"
          className={`form-input ${styles.input}`}
          placeholder="e.g. 2000"
          value={filters.max_cost_for_two ?? ""}
          onChange={(e) =>
            onChange({ ...filters, max_cost_for_two: e.target.value })
          }
        />
      </div>

      <div className={`${styles.item} ${styles.searchItem}`}>
        <label className={styles.label} htmlFor="filter-search">
          Search results
        </label>
        <div className={styles.searchWrap}>
          <span className={styles.searchIcon} aria-hidden>
            🔍
          </span>
          <input
            id="filter-search"
            type="text"
            className={`form-input ${styles.input} ${styles.searchInput}`}
            placeholder="Search by name or dish…"
            value={filters.search_text || ""}
            onChange={(e) =>
              onChange({ ...filters, search_text: e.target.value })
            }
          />
        </div>
      </div>
    </div>
  );
}
