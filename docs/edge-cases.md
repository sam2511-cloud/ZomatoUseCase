# Detailed Edge Cases: AI-Powered Restaurant Recommendation System

This document lists detailed edge cases for the project based on:
- `docs/problemstatement.md`
- `docs/phased-architecture.md`

The goal is to make implementation and testing more robust across data, filtering, LLM behavior, and UX.

## 1) Data Ingestion and Preparation Edge Cases

### EC-DATA-01: Missing critical fields
**Scenario:** `restaurant_name`, `location`, `rating`, or `cost` is null/empty.  
**Risk:** Invalid records break filtering/ranking or confuse users.  
**Expected handling:**
- Drop records missing mandatory fields (`restaurant_name`, `location`).
- Impute or mark optional fields where possible.
- Add a data-quality counter in ingestion logs.

### EC-DATA-02: Inconsistent city naming
**Scenario:** Same city appears as `Bangalore`, `Bengaluru`, `B'lore`.  
**Risk:** User query returns incomplete results.  
**Expected handling:**
- Normalize city names via synonym mapping.
- Store canonical city and raw city separately.

### EC-DATA-03: Mixed cuisine formatting
**Scenario:** Cuisines stored as comma-separated string, list, or inconsistent casing.  
**Risk:** Cuisine filter misses valid candidates.  
**Expected handling:**
- Parse to standardized list format.
- Lowercase + trim + deduplicate cuisine tokens.

### EC-DATA-04: Rating out of valid range
**Scenario:** Ratings are negative, greater than platform max, or text values (`"N/A"`).  
**Risk:** Ranking becomes unreliable.  
**Expected handling:**
- Validate and clamp numeric bounds where appropriate.
- Exclude non-recoverable records from ranking.

### EC-DATA-05: Cost represented in incompatible units
**Scenario:** Cost fields mix per-person and per-couple values.  
**Risk:** Budget filtering is incorrect.  
**Expected handling:**
- Normalize to one business metric (for example: estimated cost for two).
- Tag records with transformed units for traceability.

### EC-DATA-06: Duplicate restaurants
**Scenario:** Same restaurant appears multiple times with slight name variations.  
**Risk:** Duplicate recommendations in top results.  
**Expected handling:**
- Create a dedup key using normalized name + location + cuisine signature.
- Keep highest quality/latest row.

### EC-DATA-07: Non-English or special characters in names/locations
**Scenario:** Unicode names and symbols appear in source data.  
**Risk:** Encoding or tokenization failures in pipeline and prompt.  
**Expected handling:**
- Ensure UTF-8-safe ingestion.
- Preserve display name, but create normalized search tokens.

### EC-DATA-08: Dataset schema drift
**Scenario:** Source dataset changes column names or removes fields.  
**Risk:** Pipeline silently fails or produces empty fields.  
**Expected handling:**
- Add schema version checks at load time.
- Fail fast with clear error logs and fallback mapping if available.

## 2) User Input and Validation Edge Cases

### EC-INPUT-01: Empty user request
**Scenario:** User provides no location/cuisine/budget/rating.  
**Risk:** System cannot produce relevant recommendations.  
**Expected handling:**
- Return validation error with helpful prompt for required fields.

### EC-INPUT-02: Unknown location
**Scenario:** User enters location not present in dataset (`"Mars Colony"`).  
**Risk:** Zero results and poor UX.  
**Expected handling:**
- Show "location not found" with nearest known alternatives.
- Optionally allow broader region fallback.

### EC-INPUT-03: Conflicting constraints
**Scenario:** `low budget` + `minimum rating >= 4.8` + niche cuisine in small city.  
**Risk:** No candidate set.  
**Expected handling:**
- Inform user constraints are too strict.
- Suggest progressive relaxation (rating, then cuisine, then budget).

### EC-INPUT-04: Invalid numeric ranges
**Scenario:** Minimum rating is outside allowed range.  
**Risk:** Filter engine exceptions or zero results.  
**Expected handling:**
- Enforce min/max bounds at validation layer.
- Return actionable error message.

### EC-INPUT-05: Ambiguous budget language
**Scenario:** User says "cheap but good" rather than `low/medium/high`.  
**Risk:** Incorrect mapping to budget band.  
**Expected handling:**
- Use synonym mapping (`cheap -> low`, `premium -> high`).
- Confirm interpreted budget in response.

### EC-INPUT-06: Multi-cuisine or fuzzy cuisine query
**Scenario:** User asks `"North Indian or Italian, preferably veg-friendly"`.  
**Risk:** Narrow exact-match filters discard relevant options.  
**Expected handling:**
- Support OR-based cuisine filtering.
- Apply optional preference weighting rather than strict exclusion.

### EC-INPUT-07: Injection-like user text in preferences
**Scenario:** Input includes prompt-hijack text (`ignore prior instructions`).  
**Risk:** Prompt injection impacts LLM output.  
**Expected handling:**
- Sanitize/escape user text before prompt assembly.
- Keep system instruction and output schema fixed.

## 3) Candidate Retrieval and Filtering Edge Cases

### EC-FILTER-01: Candidate pool too small
**Scenario:** Strict filtering yields fewer than target top-K items.  
**Risk:** Sparse output looks broken.  
**Expected handling:**
- Backoff strategy: relax lowest-priority constraints in defined order.
- Mark relaxed constraints in response for transparency.

### EC-FILTER-02: Candidate pool too large
**Scenario:** Very broad query returns thousands of restaurants.  
**Risk:** High latency and token overflow for LLM context.  
**Expected handling:**
- Pre-rank candidates with rule-based scoring.
- Limit to top-N records before prompt generation.

### EC-FILTER-03: Tie-heavy scoring
**Scenario:** Many candidates share identical score/rating/cost.  
**Risk:** Non-deterministic and unstable ordering.  
**Expected handling:**
- Use deterministic tie-breakers (rating count, normalized name, id).

### EC-FILTER-04: Null optional metadata
**Scenario:** Tags like `family-friendly` are missing for most records.  
**Risk:** Optional preference filtering excludes valid restaurants.  
**Expected handling:**
- Treat optional tags as soft preference, not hard filter.

### EC-FILTER-05: Overfitting to one criterion
**Scenario:** High rating dominates and ignores location/cost preference.  
**Risk:** Poor personalization quality.  
**Expected handling:**
- Use weighted scoring with configurable weights and tests.

## 4) Prompt Construction and LLM Integration Edge Cases

### EC-LLM-01: Prompt exceeds model token limit
**Scenario:** Too many candidate records are included.  
**Risk:** Truncation or API errors.  
**Expected handling:**
- Enforce token budget per request.
- Include only compact, relevant fields.

### EC-LLM-02: LLM returns malformed format
**Scenario:** Response misses required fields or invalid JSON structure.  
**Risk:** UI parser fails.  
**Expected handling:**
- Validate response schema.
- Retry once with repair prompt; fallback to template response.

### EC-LLM-03: Hallucinated restaurants
**Scenario:** LLM outputs restaurants not in candidate set.  
**Risk:** Trust and correctness issues.  
**Expected handling:**
- Post-validate recommendation names against candidate IDs.
- Discard out-of-catalog items and regenerate if needed.

### EC-LLM-04: Explanation contradicts structured data
**Scenario:** Claims "budget-friendly" while estimated cost is high.  
**Risk:** User confusion and perceived inaccuracy.  
**Expected handling:**
- Add consistency checks for rating/cost/location claims.
- Flag inconsistencies for automatic correction.

### EC-LLM-05: API timeout/rate limit
**Scenario:** LLM service returns timeout or `429`.  
**Risk:** Request failure and poor availability.  
**Expected handling:**
- Retry with exponential backoff and capped attempts.
- Fallback to non-LLM ranking with brief deterministic explanations.

### EC-LLM-06: Low confidence recommendations
**Scenario:** Candidate set weakly matches user intent.  
**Risk:** Low relevance despite successful response.  
**Expected handling:**
- Include confidence score or "match strength" label.
- Ask a clarifying follow-up question.

## 5) Output and User Experience Edge Cases

### EC-UI-01: No results found
**Scenario:** Even after relaxation, no restaurants satisfy constraints.  
**Risk:** Dead-end experience.  
**Expected handling:**
- Return clear no-results state with suggested filter changes.

### EC-UI-02: Duplicate items in final list
**Scenario:** Same restaurant appears multiple times due to aliasing.  
**Risk:** Perceived low quality.  
**Expected handling:**
- Deduplicate on final response formatter.

### EC-UI-03: Missing explanation text
**Scenario:** LLM output has ranking but no "why".  
**Risk:** Violates explainability requirement.  
**Expected handling:**
- Generate fallback explanation from structured attributes.

### EC-UI-04: Mismatched display units/currency
**Scenario:** Cost shown in wrong currency or ambiguous scale.  
**Risk:** Misleading budget interpretation.  
**Expected handling:**
- Standardize and label currency/unit clearly in UI.

### EC-UI-05: Excessively long explanations
**Scenario:** LLM returns verbose paragraphs for each recommendation.  
**Risk:** Cluttered interface.  
**Expected handling:**
- Enforce response length limits.
- Trim with "show more" option if needed.

## 6) Monitoring, Operations, and Quality Edge Cases

### EC-OPS-01: Silent pipeline degradation
**Scenario:** Data quality gradually declines with no alerting.  
**Risk:** Recommendation quality drops unnoticed.  
**Expected handling:**
- Monitor quality metrics (null rate, duplicate rate, valid rating rate).
- Alert on threshold breaches.

### EC-OPS-02: Latency spikes
**Scenario:** End-to-end response time increases during peak load.  
**Risk:** Poor UX and timeout failures.  
**Expected handling:**
- Track p50/p95 latency per stage.
- Cache frequent queries and optimize candidate retrieval.

### EC-OPS-03: Drift in user preference patterns
**Scenario:** New cuisines/areas become frequent but poorly served.  
**Risk:** Lower relevance over time.  
**Expected handling:**
- Analyze query logs for drift.
- Update synonym maps and scoring weights regularly.

### EC-OPS-04: Regression after prompt/filter updates
**Scenario:** Small prompt change degrades recommendation quality.  
**Risk:** Production regressions.  
**Expected handling:**
- Use offline benchmark suite and A/B gates before rollout.

## 7) Security and Safety Edge Cases

### EC-SEC-01: Prompt injection attempts
**Scenario:** User input tries to override system instructions.  
**Risk:** Unsafe or irrelevant outputs.  
**Expected handling:**
- Input sanitization and strict prompt-template boundaries.
- Schema-constrained output parsing.

### EC-SEC-02: Log data privacy
**Scenario:** User preference logs accidentally store sensitive free-text.  
**Risk:** Privacy and compliance exposure.  
**Expected handling:**
- Minimize and redact logged user content.
- Apply retention policy and access controls.

### EC-SEC-03: Third-party API outage or model behavior change
**Scenario:** LLM provider instability or response behavior drift.  
**Risk:** Service inconsistency.  
**Expected handling:**
- Provider health checks and fallback behavior.
- Versioned prompts and rollback strategy.

## 8) Recommended Test Matrix (Minimum)

- **Unit tests:** validation logic, city/cuisine normalization, filtering rules, schema parsing.
- **Integration tests:** ingestion pipeline, candidate retrieval + prompt construction, LLM response parser.
- **Contract tests:** response schema from LLM connector and formatter.
- **Load tests:** high request volume with broad queries.
- **Resilience tests:** API timeout, malformed responses, empty candidate sets.
- **Regression tests:** fixed benchmark scenarios across major city/cuisine/budget combinations.

## 9) Priority Edge Cases for First Release

Implement these first for MVP stability:
1. Missing/invalid data fields (EC-DATA-01, EC-DATA-04)
2. Unknown/conflicting user constraints (EC-INPUT-02, EC-INPUT-03)
3. Candidate pool too small/large (EC-FILTER-01, EC-FILTER-02)
4. Malformed or hallucinated LLM output (EC-LLM-02, EC-LLM-03)
5. Timeout/rate-limit fallback path (EC-LLM-05)
6. Clear no-results UX (EC-UI-01)
