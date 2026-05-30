import styles from "./SiteFooter.module.css";

export default function SiteFooter() {
  return (
    <footer className={styles.footer}>
      <div className={styles.inner}>
        <div className={styles.brandBlock}>
          <strong className={styles.brand}>DineWise</strong>
          <p className={styles.tagline}>
            Powered by AI · Data from curated restaurant dataset
          </p>
        </div>
        <nav className={styles.links} aria-label="Footer">
          <a href="#">Privacy Policy</a>
          <a href="#">Terms of Service</a>
          <a href="#">Contact Support</a>
        </nav>
        <p className={styles.copy}>© {new Date().getFullYear()} DineWise Inc.</p>
      </div>
    </footer>
  );
}
