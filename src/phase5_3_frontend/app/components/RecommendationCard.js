"use client";
import { restaurantImageSrc } from "../lib/restaurantImages";
import styles from "./RecommendationCard.module.css";

function MatchBadge({ score }) {
  const pct = Math.round(score * 100);
  return <span className={styles.matchBadge}>{pct}% Match</span>;
}

function RatingBadge({ rating }) {
  return (
    <span className={styles.ratingBadge}>
      <span className={styles.star} aria-hidden>
        ★
      </span>
      <span className={styles.ratingNum}>{rating.toFixed(1)}</span>
    </span>
  );
}

export default function RecommendationCard({ item, index, imageUrl }) {
  const src =
    imageUrl ||
    restaurantImageSrc(
      item.title,
      item.subtitle,
      item.explanation,
      item.rank ?? index
    );

  return (
    <article
      className={`${styles.card} animate-fade-up`}
      style={{ animationDelay: `${index * 0.06}s` }}
      id={`rec-card-${item.rank}`}
    >
      <div className={styles.imageWrap}>
        {/* eslint-disable-next-line @next/next/no-img-element */}
        <img
          className={styles.image}
          src={src}
          alt={`${item.title} restaurant`}
          loading="lazy"
          width={520}
          height={300}
        />
        <MatchBadge score={item.match_score} />
        <RatingBadge rating={item.rating} />
      </div>

      <div className={styles.body}>
        <div className={styles.titleRow}>
          <h3 className={styles.title}>{item.title}</h3>
          <button
            type="button"
            className={styles.saveBtn}
            aria-label={`Save ${item.title}`}
          >
            <svg
              width="18"
              height="18"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              aria-hidden
            >
              <path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z" />
            </svg>
          </button>
        </div>
        <p className={styles.subline}>
          <span>{item.subtitle}</span>
          <span className={styles.dot}> · </span>
          <span className={styles.price}>
            ₹{item.estimated_cost_for_two.toLocaleString("en-IN")} for two
          </span>
        </p>

        <blockquote className={styles.quote}>{item.explanation}</blockquote>

        <button type="button" className={styles.cta}>
          View Details
        </button>
      </div>
    </article>
  );
}
