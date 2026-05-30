"use client";
import { restaurantImageSrc } from "../lib/restaurantImages";
import styles from "./RecommendationList.module.css";

export default function RecommendationList({ items, imageMap }) {
  if (!items?.length) return null;
  return (
    <ul className={styles.list} id="recommendation-list">
      {items.map((item, index) => (
        <li key={item.rank} className={styles.row}>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img
            className={styles.thumb}
            src={
              imageMap?.get(item.rank) ||
              restaurantImageSrc(
                item.title,
                item.subtitle,
                item.explanation,
                item.rank ?? index
              )
            }
            alt={`${item.title} restaurant`}
            width={88}
            height={88}
            loading="lazy"
          />
          <div className={styles.main}>
            <div className={styles.top}>
              <h3 className={styles.title}>{item.title}</h3>
              <span className={styles.match}>
                {Math.round(item.match_score * 100)}% match
              </span>
            </div>
            <p className={styles.meta}>
              {item.subtitle} · ₹{item.estimated_cost_for_two.toLocaleString("en-IN")}{" "}
              for two · ★ {item.rating.toFixed(1)}
            </p>
            <p className={styles.expl}>{item.explanation}</p>
          </div>
          <button type="button" className={styles.cta}>
            View Details
          </button>
        </li>
      ))}
    </ul>
  );
}
