"use client";
import styles from "./RecommendationCard.module.css";

function StarRating({ rating }) {
  const full = Math.floor(rating);
  const half = rating - full >= 0.5;
  const empty = 5 - full - (half ? 1 : 0);
  return (
    <span className={styles.stars} aria-label={`${rating} out of 5 stars`}>
      {"★".repeat(full)}
      {half && "½"}
      {"☆".repeat(empty)}
    </span>
  );
}

function ScoreBadge({ score }) {
  const pct = Math.round(score * 100);
  const color = pct >= 75 ? "var(--success)" : pct >= 50 ? "var(--warning)" : "var(--text-muted)";
  return (
    <span className={styles.badge} style={{ "--badge-color": color }}>
      {pct}% match
    </span>
  );
}

export default function RecommendationCard({ item, index }) {
  return (
    <article
      className={`glass-card ${styles.card} animate-fade-up`}
      style={{ animationDelay: `${index * 0.08}s` }}
      id={`rec-card-${item.rank}`}
    >
      <div className={styles.rankBadge}>#{item.rank}</div>

      <div className={styles.body}>
        <div className={styles.top}>
          <h3 className={styles.title}>{item.title}</h3>
          <ScoreBadge score={item.match_score} />
        </div>

        <p className={styles.subtitle}>{item.subtitle}</p>

        <div className={styles.meta}>
          <span className={styles.metaItem}>
            <StarRating rating={item.rating} />
            <span>{item.rating.toFixed(1)}</span>
          </span>
          <span className={styles.metaItem}>
            💰 ₹{item.estimated_cost_for_two.toLocaleString()} for two
          </span>
        </div>

        <div className={styles.explanation}>
          <span className={styles.explLabel}>Why this pick?</span>
          <p>{item.explanation}</p>
        </div>
      </div>
    </article>
  );
}
