"use client";
import styles from "./ComparisonBanner.module.css";

export default function ComparisonBanner({ summary }) {
  if (!summary) return null;
  return (
    <div className={styles.banner} id="comparison-banner">
      <span className={styles.icon}>📊</span>
      <p className={styles.text}>{summary}</p>
    </div>
  );
}
