"use client";
import { useState } from "react";
import styles from "./PreferenceForm.module.css";

const BUDGET_OPTIONS = [
  { value: "low", label: "Budget Friendly", hint: "₹0 – ₹700" },
  { value: "medium", label: "Mid Range", hint: "₹700 – ₹1,800" },
  { value: "high", label: "Fine Dining", hint: "₹1,800+" },
];

export default function PreferenceForm({ onSubmit, loading }) {
  const [form, setForm] = useState({
    location: "",
    budget: "medium",
    cuisine: "",
    minimum_rating: "3.5",
    additional_preferences: "",
  });

  const update = (field) => (e) =>
    setForm((prev) => ({ ...prev, [field]: e.target.value }));

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(form);
  };

  return (
    <form className={styles.form} onSubmit={handleSubmit} id="preference-form">
      <div className={styles.header}>
        <div className={styles.logo}>
          <span className={styles.logoIcon}>🍽️</span>
          <h1 className={styles.title}>
            Zomato <span className={styles.highlight}>AI</span>
          </h1>
        </div>
        <p className={styles.subtitle}>
          Tell us what you&apos;re craving. Our AI finds the perfect match.
        </p>
      </div>

      <div className={styles.grid}>
        <div className="form-group">
          <label className="form-label" htmlFor="location">Location</label>
          <input
            id="location"
            className="form-input"
            placeholder="e.g. Bangalore, Mumbai, Delhi"
            value={form.location}
            onChange={update("location")}
            required
            minLength={2}
          />
        </div>

        <div className="form-group">
          <label className="form-label" htmlFor="cuisine">Cuisine</label>
          <input
            id="cuisine"
            className="form-input"
            placeholder="e.g. Italian, North Indian, Chinese"
            value={form.cuisine}
            onChange={update("cuisine")}
            required
            minLength={2}
          />
        </div>

        <div className="form-group">
          <label className="form-label">Budget</label>
          <div className={styles.budgetGroup}>
            {BUDGET_OPTIONS.map((opt) => (
              <button
                key={opt.value}
                type="button"
                className={`${styles.budgetBtn} ${form.budget === opt.value ? styles.budgetActive : ""}`}
                onClick={() => setForm((p) => ({ ...p, budget: opt.value }))}
              >
                <span className={styles.budgetLabel}>{opt.label}</span>
                <span className={styles.budgetHint}>{opt.hint}</span>
              </button>
            ))}
          </div>
        </div>

        <div className="form-group">
          <label className="form-label" htmlFor="minimum_rating">
            Min Rating — {form.minimum_rating}★
          </label>
          <input
            id="minimum_rating"
            type="range"
            min="0"
            max="5"
            step="0.5"
            value={form.minimum_rating}
            onChange={update("minimum_rating")}
            className={styles.slider}
          />
          <div className={styles.sliderLabels}>
            <span>0</span><span>2.5</span><span>5</span>
          </div>
        </div>

        <div className={`form-group ${styles.spanFull}`}>
          <label className="form-label" htmlFor="additional_preferences">
            Additional Preferences
          </label>
          <input
            id="additional_preferences"
            className="form-input"
            placeholder="e.g. rooftop, live music, pet friendly"
            value={form.additional_preferences}
            onChange={update("additional_preferences")}
          />
        </div>
      </div>

      <button
        type="submit"
        className="btn btn-primary"
        disabled={loading || !form.location || !form.cuisine}
        id="submit-btn"
        style={{ width: "100%", marginTop: 8 }}
      >
        {loading ? (
          <>
            <span className={styles.spinner} /> Finding restaurants…
          </>
        ) : (
          "✨ Get Recommendations"
        )}
      </button>
    </form>
  );
}
