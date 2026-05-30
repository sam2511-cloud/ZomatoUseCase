"use client";
import styles from "./ComparisonBanner.module.css";

function highlightSummary(text) {
  if (!text) return null;

  const parts = text.split(/(\*\*[^*]+\*\*)/g);
  if (parts.length === 1) {
    const segments = text.split(
      /(\b(?:Best match|Highest rating|Most budget-friendly|Italian preference|medium budget|4\+ rating|\d+(?:\.\d+)?%|\d+(?:\.\d+)?)\b|[A-Z][a-zA-Z0-9\s&'-]{2,}(?=\s*\())/g
    );
    return segments.map((segment, i) => {
      if (!segment) return null;
      const isHighlight =
        /^(Best match|Highest rating|Most budget-friendly|Italian preference|medium budget|4\+ rating|\d)/.test(
          segment
        ) || /^[A-Z][a-zA-Z]/.test(segment);
      return isHighlight ? (
        <strong key={i} className={styles.highlight}>
          {segment}
        </strong>
      ) : (
        <span key={i}>{segment}</span>
      );
    });
  }

  return parts.map((part, i) => {
    if (part.startsWith("**") && part.endsWith("**")) {
      return (
        <strong key={i} className={styles.highlight}>
          {part.slice(2, -2)}
        </strong>
      );
    }
    return <span key={i}>{part}</span>;
  });
}

export default function ComparisonBanner({ summary }) {
  if (!summary) return null;
  return (
    <div className={styles.banner} id="comparison-banner">
      <div className={styles.iconWrap} aria-hidden>
        <span className={styles.robot}>🤖</span>
      </div>
      <p className={styles.text}>{highlightSummary(summary)}</p>
    </div>
  );
}
