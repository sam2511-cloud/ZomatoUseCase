"use client";
import { useState } from "react";
import {
  ADDITIONAL_PREFERENCE_OPTIONS,
  BUDGET_OPTIONS,
  CUISINE_OPTIONS,
  LOCATION_OPTIONS,
} from "../lib/formOptions";
import styles from "./PreferenceForm.module.css";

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

  const isValid = form.location && form.cuisine && form.budget;

  return (
    <form className={styles.form} onSubmit={handleSubmit} id="preference-form">
      <div className={styles.header}>
        <h1 className={styles.title}>Your preferences</h1>
        <p className={styles.subtitle}>
          DineWise uses these signals to rank restaurants for you.
        </p>
      </div>

      <div className={styles.grid}>
        <div className="form-group">
          <label className="form-label" htmlFor="location">
            Location
          </label>
          <select
            id="location"
            className="form-select"
            value={form.location}
            onChange={update("location")}
            required
          >
            <option value="" disabled>
              Select location
            </option>
            {LOCATION_OPTIONS.map((loc) => (
              <option key={loc} value={loc}>
                {loc}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label className="form-label" htmlFor="cuisine">
            Cuisine
          </label>
          <select
            id="cuisine"
            className="form-select"
            value={form.cuisine}
            onChange={update("cuisine")}
            required
          >
            <option value="" disabled>
              Select cuisine
            </option>
            {CUISINE_OPTIONS.map((cuisine) => (
              <option key={cuisine} value={cuisine}>
                {cuisine}
              </option>
            ))}
          </select>
        </div>

        <div className="form-group">
          <label className="form-label" htmlFor="budget">
            Budget
          </label>
          <select
            id="budget"
            className="form-select"
            value={form.budget}
            onChange={update("budget")}
            required
          >
            {BUDGET_OPTIONS.map((opt) => (
              <option key={opt.value} value={opt.value}>
                {opt.label}
              </option>
            ))}
          </select>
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
            <span>0</span>
            <span>2.5</span>
            <span>5</span>
          </div>
        </div>

        <div className={`form-group ${styles.spanFull}`}>
          <label className="form-label" htmlFor="additional_preferences">
            Additional preferences
          </label>
          <select
            id="additional_preferences"
            className="form-select"
            value={form.additional_preferences}
            onChange={update("additional_preferences")}
          >
            {ADDITIONAL_PREFERENCE_OPTIONS.map((opt) => (
              <option key={opt.label} value={opt.value}>
                {opt.label}
              </option>
            ))}
          </select>
        </div>
      </div>

      <button
        type="submit"
        className="btn btn-primary"
        disabled={loading || !isValid}
        id="submit-btn"
        style={{ width: "100%", marginTop: 8 }}
      >
        {loading ? (
          <>
            <span className={styles.spinner} /> Finding restaurants…
          </>
        ) : (
          "Get recommendations"
        )}
      </button>
    </form>
  );
}
