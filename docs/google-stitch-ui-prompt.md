# Google Stitch UI Prompt — Zomato AI Restaurant Recommendations

Use this document to generate high-fidelity UI mockups and prototypes in [Google Stitch](https://stitch.withgoogle.com) for the **Next.js** frontend (Phase 8). Stitch exports HTML/Tailwind or React-style markup; you will adapt exports into a Next.js App Router project.

**Related docs:** `docs/problemstatement.md`, `docs/phased-architecture.md` (Phase 8), `docs/edge-cases.md` (UX states EC-UI-01–05)

---

## How to use in Google Stitch

1. Open [stitch.withgoogle.com](https://stitch.withgoogle.com) and create a new project.
2. **Optional style reference:** Paste `https://www.zomato.com` in the prompt box so Stitch extracts food-discovery visual tokens (red accent, card density, typography). Do not copy Zomato branding literally—use “Zomato-inspired food discovery” only.
3. Paste the **Master prompt** below (Experimental mode for higher fidelity, or Standard for faster drafts).
4. Generate up to **5 connected screens** in one run, or add screens one at a time and use **Stitch → Prototype** to link flows.
5. Iterate with the **Follow-up prompts** section (voice or chat).
6. Export **DESIGN.md** / design tokens and screen assets for the Next.js implementation.

---

## Product summary (for context)

**App name (working):** DineWise — AI Restaurant Recommendations  
**One-liner:** Users enter dining preferences; the backend filters a Zomato dataset and an LLM ranks restaurants with explainable “why this match” text.  
**Primary user flow:** Preferences form → loading → ranked results (cards by default) → optional quick filters → empty/error recovery states.

**Target stack for implementation:** Next.js 14+ (App Router), TypeScript, Tailwind CSS, responsive mobile-first.

---

## Design system (apply to all screens)

| Token | Value / guidance |
|--------|------------------|
| **Primary** | `#E23744` (warm red, Zomato-inspired) |
| **Primary hover** | `#CB202D` |
| **Background** | `#FAFAFA` (page), `#FFFFFF` (cards) |
| **Text primary** | `#1C1C1C` |
| **Text secondary** | `#696969` |
| **Success / rating** | `#24963F` for high ratings; amber for 3.5–4.0 |
| **Border** | `#E8E8E8`, 1px, radius `12px` on cards, `8px` on inputs |
| **Font** | Inter or system sans; headings semibold 600–700 |
| **Spacing** | 8px grid; comfortable touch targets (min 44px) on mobile |
| **Imagery** | Placeholder food/restaurant thumbnails (rounded corners), not real brand logos |
| **Tone** | Friendly, trustworthy, concise—no jargon about “LLM” in primary UI copy |

**Accessibility:** WCAG AA contrast on text; visible focus rings; form labels always visible (not placeholder-only).

---

## Screens to generate (7 screens)

| # | Screen ID | Purpose |
|---|-----------|---------|
| 1 | `preferences` | Collect user preferences (main entry) |
| 2 | `loading` | Full-page or inline loading while recommendations generate |
| 3 | `results-cards` | Default results view (`view_mode: cards`) |
| 4 | `results-list` | Alternate compact list view |
| 5 | `results-empty` | No matches after filters |
| 6 | `results-error` | API/LLM failure with recovery |
| 7 | `results-mobile` | Mobile-first variant of results (optional if multi-screen limit reached) |

**Navigation flow:** `preferences` → `loading` → `results-cards` | `results-list` | `results-empty` | `results-error`

---

## Data contract (use realistic placeholder copy)

### Preference form fields (Phase 2)

| Field | UI control | Notes |
|--------|------------|--------|
| `location` | Text input with city autocomplete styling | Required, e.g. “Bangalore” |
| `budget` | Segmented control or chips | `low` \| `medium` \| `high` |
| `cuisine` | Text input or chip picker | Required, e.g. “Italian” |
| `minimum_rating` | Slider 0–5 or star selector | Step 0.5 |
| `additional_preferences` | Optional textarea | e.g. “family-friendly, outdoor seating” |

**Primary CTA:** “Get recommendations”

### Results payload (`RecommendationView`, Phase 5)

| Field | UI usage |
|--------|----------|
| `headline` | Page title, e.g. “Top picks for you in Bangalore” |
| `comparison_summary` | Highlight banner below headline (1–3 sentences) |
| `view_mode` | Toggle: Cards \| List \| Table |
| `items[]` | Each card/row shows: `rank`, `title`, `subtitle` (location/cuisine), `rating`, `estimated_cost_for_two` (label “₹ for two”), `match_score` (0–100% badge), `explanation` (collapsible or always visible, max ~3 lines) |
| `empty_state` | `title`, `message`, `suggestions[]` as bullet chips |
| `error_state` | `title`, `message`, `action_hint` + “Try again” button |

### Quick filters (toolbar on results)

- **Min match score** — slider or dropdown (0–100%)
- **Max budget for two** — numeric input (₹)
- **Search** — text filter on restaurant name/subtitle

---

## Master prompt (copy everything below into Stitch)

```
Design a complete, high-fidelity web app UI for "DineWise" — an AI-powered restaurant recommendation product inspired by Zomato food discovery (not a copy of Zomato branding). Target implementation: Next.js 14 App Router, TypeScript, Tailwind CSS. Desktop-first with a responsive mobile layout.

PRODUCT CONTEXT
Users enter location, budget tier (low/medium/high), cuisine, minimum rating (0–5), and optional notes. The system returns ranked restaurants with AI explanations. The UI must feel modern, trustworthy, and food-forward.

DESIGN SYSTEM
- Primary red #E23744, hover #CB202D
- Background #FAFAFA, cards white #FFFFFF, borders #E8E8E8
- Text #1C1C1C primary, #696969 secondary
- Font: Inter, 8px spacing grid, 12px card radius, 8px input radius
- Rating green #24963F for 4.0+, subtle badges for match score percentage
- Accessible contrast, visible focus states, clear form labels

GENERATE THESE 7 CONNECTED SCREENS:

1) PREFERENCES (home)
- Top nav: logo "DineWise", subtle tagline "Personalized picks, explained"
- Hero section with short value prop (1 sentence)
- Form card with fields: City/Location (required), Budget chips (Low / Medium / High), Cuisine (required), Minimum rating slider 0–5 with live value, Optional notes textarea
- Inline validation hint styling (error state under field) — show one example error on Location empty
- Primary button: "Get recommendations" (full width on mobile)
- Footer: "Powered by AI · Data from curated restaurant dataset"

2) LOADING
- Same header as preferences
- Centered loading card: animated skeleton for 3 restaurant cards + spinner
- Copy: "Finding the best matches for you…" and subtext "Comparing options in Bangalore · Italian · Medium budget"
- Progress feel (indeterminate bar or pulsing dots)

3) RESULTS — CARDS (default)
- Sticky header: back link, headline "Top picks for you in Bangalore", view toggle Cards | List | Table (Cards selected)
- Comparison summary banner (soft red tint background): "These three spots balance your Italian preference, medium budget, and 4+ rating ask. Truffles leads on ambience; Mainland China is best value."
- Quick filter bar: Min match score dropdown, Max ₹ for two input, Search restaurants input, "Apply filters" ghost button
- 3–5 recommendation cards, each showing:
  - Rank badge (#1, #2…)
  - Restaurant name (title), subtitle "Indiranagar · Italian, Continental"
  - Star rating 4.5, cost "₹1,200 for two", match score pill "92% match"
  - 2–3 line AI explanation in a light quote block: "Great fit because…"
  - Secondary actions: "View details" outline, "Save" icon
- Floating or inline "Refine preferences" link

4) RESULTS — LIST
- Same header and comparison banner as cards
- Compact rows: rank, name, rating, cost, match %, chevron; explanation expands on row tap (show one expanded row)
- Table column headers if Table tab is shown in toggle (design table state in same frame or note as variant)

5) EMPTY STATE
- Illustration or icon (empty plate / search)
- Title: "No restaurants match your filters"
- Message: "Try lowering your minimum match score or increasing your budget."
- Suggestion chips: "Lower min rating to 3.5", "Try nearby areas", "Switch to Chinese cuisine", "Clear all filters"
- Buttons: primary "Adjust preferences", secondary "Clear filters"

6) ERROR STATE
- Friendly error illustration
- Title: "We couldn't load recommendations"
- Message: "The recommendation service timed out. Your preferences are saved."
- Action hint text + primary "Try again" and secondary "Edit preferences"
- Small technical detail collapsed: "Error code: TIMEOUT" (for dev handoff)

7) MOBILE RESULTS (narrow ~390px)
- Single column cards, sticky bottom filter sheet trigger "Filters", hamburger-safe header
- Same content as results-cards optimized for thumb reach

INTERACTION & PROTOTYPE
- Wire: Preferences → Loading → Results Cards
- From Results, toggling List updates layout; Filters opens filter controls
- Empty and Error are reachable states from Results (show as separate artboards)

OUTPUT EXPECTATIONS
- Production-quality layout spacing, realistic Indian city and restaurant names in mock data
- Use ₹ for currency, label "for two" on cost
- Do not use real Zomato logo; original "DineWise" branding only
- Component-friendly structure (cards, buttons, inputs reusable in Next.js)
```

---

## Per-screen prompts (if generating one screen at a time)

Use these after the master prompt if you need to refine individual artboards.

### Screen 1 — Preferences

```
Next.js web app screen: DineWise preference form. Zomato-inspired food discovery aesthetic, primary #E23744, Inter font, white form card on #FAFAFA. Fields: location text, budget chips (low/medium/high), cuisine text, rating slider 0-5, optional notes textarea. CTA "Get recommendations". Show one inline validation error under location. Mobile-responsive.
```

### Screen 2 — Loading

```
Loading state for DineWise restaurant recommender. Header consistent with app. Center card with skeleton restaurant rows, spinner, text "Finding the best matches for you…" Subtext with sample filters: Bangalore, Italian, medium budget. Next.js + Tailwind styling.
```

### Screen 3 — Results (cards)

```
DineWise results page, cards view. Headline, comparison summary banner, filter bar (min match %, max cost ₹, search). Five restaurant cards with rank, name, location/cuisine subtitle, rating, ₹ for two, match % badge, AI explanation quote. View toggle Cards/List/Table. Primary red #E23744. Next.js-ready component layout.
```

### Screen 4 — Results (list)

```
DineWise results list view. Compact rows with expand for AI explanation. Same filters and comparison banner as cards view. Match score and cost visible per row.
```

### Screen 5 — Empty state

```
DineWise empty results state. No matches message, 4 suggestion chips, buttons Adjust preferences and Clear filters. Friendly minimal illustration. Zomato-inspired red accent.
```

### Screen 6 — Error state

```
DineWise error state. Service timeout message, Try again and Edit preferences buttons, collapsed error code. Calm, trustworthy tone—not alarming red everywhere.
```

---

## Follow-up prompts (iterate in Stitch chat)

| Goal | Prompt |
|------|--------|
| Tighten mobile | `Make the preferences and results screens mobile-first at 390px width with bottom-safe CTA and sticky filter bar.` |
| Dark mode variant | `Add a dark mode variant using #121212 background and #FFFFFF text, keeping primary #E23744.` |
| Shorter explanations | `Limit AI explanation text to 2 lines with a "Read more" expand on each card.` |
| Accessibility | `Increase contrast on secondary text, add visible 2px focus rings on all interactive elements, and ensure form labels are always visible.` |
| Table view | `Add a Table tab state with columns: Rank, Restaurant, Rating, Cost for two, Match %, Actions.` |
| Design system export | `Extract DESIGN.md with color tokens, typography scale, spacing, and component names for Next.js + Tailwind.` |

---

## Next.js implementation handoff

After Stitch export:

1. **Scaffold:** `npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir`
2. **Map routes (App Router):**
   - `/` — preferences form
   - `/recommendations` — results (reads `view_mode` from state or query)
   - Use parallel routes or query `?state=loading|empty|error` for dev previews
3. **Map Stitch components → React:**
   - `PreferenceForm` → calls `POST /preferences/validate-and-map` (Phase 2)
   - Pipeline: Phase 3 → 4 → 5 APIs (or single BFF gateway)
   - `RecommendationView` TypeScript interface mirrors `src/phase5_presentation_experience/schemas.py`
4. **Replace mock data** with API responses; keep Stitch layout/CSS as Tailwind classes in `components/`.
5. **States:** Implement `empty_state` and `error_state` from API payload (see `docs/edge-cases.md` EC-UI-01–05).
6. **Do not** ship Stitch-exported API keys or hardcoded Groq credentials—use server-side env in Next.js Route Handlers only.

---

## Sample mock content (for Stitch placeholders)

Use consistent sample data across screens so prototypes feel coherent:

| Rank | Title | Subtitle | Rating | ₹ for two | Match |
|------|--------|----------|--------|-----------|-------|
| 1 | Truffles | Indiranagar · Italian | 4.6 | 1,800 | 94% |
| 2 | Toscano | MG Road · Italian, European | 4.4 | 1,400 | 91% |
| 3 | Mainland China | Koramangala · Chinese, Asian | 4.3 | 1,000 | 88% |

**Comparison summary (sample):**  
“Truffles scores highest on ambience and your 4+ rating bar; Mainland China is the best value within medium budget; Toscano balances both for date-night Italian.”

---

## Checklist before sharing designs with developers

- [ ] All 7 screens generated and linked in prototype
- [ ] Preference form fields match Phase 2 schema (`location`, `budget`, `cuisine`, `minimum_rating`, `additional_preferences`)
- [ ] Results show fields from `RecommendationCard` (`rank`, `title`, `subtitle`, `rating`, `estimated_cost_for_two`, `match_score`, `explanation`)
- [ ] Quick filters visible: min match score, max cost for two, search text
- [ ] Empty and error states designed (not only happy path)
- [ ] Mobile breakpoint reviewed
- [ ] DESIGN.md or token export saved for Tailwind config
- [ ] Branding is original (DineWise), not Zomato trademark assets
