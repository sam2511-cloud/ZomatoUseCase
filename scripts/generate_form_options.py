"""Generate frontend dropdown options from processed restaurant data."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "data" / "processed" / "restaurants_cleaned.csv"
OUT = ROOT / "src" / "phase5_3_frontend" / "app" / "lib" / "formOptions.js"


def main() -> None:
    df = pd.read_csv(CSV)
    locations = sorted(
        {x.strip().title() for x in df["location"].dropna().unique() if str(x).strip()}
    )
    cuisines: set[str] = set()
    for raw in df["cuisines"].dropna():
        for part in str(raw).replace("/", ",").replace("|", ",").split(","):
            token = part.strip().title()
            if token:
                cuisines.add(token)
    cuisine_list = sorted(cuisines)

    lines = [
        "/** Dropdown options for the preference form (from processed dataset). */",
        "",
        f"export const LOCATION_OPTIONS = {json.dumps(locations, indent=2)};",
        "",
        f"export const CUISINE_OPTIONS = {json.dumps(cuisine_list, indent=2)};",
        "",
        "export const BUDGET_OPTIONS = [",
        '  { value: "low", label: "Budget Friendly (₹0 – ₹700)" },',
        '  { value: "medium", label: "Mid Range (₹700 – ₹1,800)" },',
        '  { value: "high", label: "Fine Dining (₹1,800+)" },',
        "];",
        "",
        "export const ADDITIONAL_PREFERENCE_OPTIONS = [",
        '  { value: "", label: "None" },',
        '  { value: "vegetarian only", label: "Vegetarian only" },',
        '  { value: "vegan options", label: "Vegan options" },',
        '  { value: "family-friendly", label: "Family-friendly" },',
        '  { value: "quiet place for a date", label: "Quiet / date night" },',
        '  { value: "outdoor seating", label: "Outdoor seating" },',
        '  { value: "rooftop", label: "Rooftop" },',
        '  { value: "live music", label: "Live music" },',
        '  { value: "pet friendly", label: "Pet friendly" },',
        '  { value: "late night", label: "Late night" },',
        '  { value: "quick service", label: "Quick service" },',
        '  { value: "fine dining ambience", label: "Fine dining ambience" },',
        "];",
        "",
    ]
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"Wrote {OUT} ({len(locations)} locations, {len(cuisine_list)} cuisines)")


if __name__ == "__main__":
    main()
