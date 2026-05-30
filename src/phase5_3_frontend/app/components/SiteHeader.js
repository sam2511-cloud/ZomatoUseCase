"use client";

import styles from "./SiteHeader.module.css";

export default function SiteHeader({ showBack, onBack }) {
  return (
    <header className={styles.header}>
      <div className={styles.inner}>
        <div className={styles.left}>
          {showBack ? (
            <button
              type="button"
              className={styles.back}
              onClick={onBack}
              aria-label="Back to preferences"
            >
              ←
            </button>
          ) : (
            <span className={styles.backPlaceholder} aria-hidden />
          )}
          <span className={styles.brand}>DineWise</span>
        </div>

        <nav className={styles.nav} aria-label="Primary">
          <span className={`${styles.navLink} ${styles.navActive}`}>Discover</span>
          <span className={`${styles.navLink} ${styles.navMuted}`}>Saved</span>
          <span className={`${styles.navLink} ${styles.navMuted}`}>AI Chat</span>
        </nav>

        <div className={styles.right}>
          <button type="button" className={styles.iconBtn} aria-label="Notifications">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden>
              <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9" />
              <path d="M13.73 21a2 2 0 0 1-3.46 0" />
            </svg>
          </button>
          <button type="button" className={styles.avatar} aria-label="Account">
            <span />
          </button>
        </div>
      </div>
    </header>
  );
}
