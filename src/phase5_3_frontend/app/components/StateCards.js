"use client";
import styles from "./StateCards.module.css";

export function EmptyState({ data }) {
  if (!data) return null;
  return (
    <div className={styles.card} id="empty-state">
      <span className={styles.icon}>🔍</span>
      <h3 className={styles.title}>{data.title}</h3>
      <p className={styles.message}>{data.message}</p>
      {data.suggestions?.length > 0 && (
        <ul className={styles.suggestions}>
          {data.suggestions.map((s, i) => (
            <li key={i}>{s}</li>
          ))}
        </ul>
      )}
    </div>
  );
}

export function ErrorState({ data }) {
  if (!data) return null;
  return (
    <div className={`${styles.card} ${styles.error}`} id="error-state">
      <span className={styles.icon}>⚠️</span>
      <h3 className={styles.title}>{data.title}</h3>
      <p className={styles.message}>{data.message}</p>
      <p className={styles.hint}>{data.action_hint}</p>
    </div>
  );
}
