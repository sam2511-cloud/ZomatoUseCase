# Phase 5 Implementation Guide (Presentation and Experience Layer)

Phase 5 is implemented in a separate folder:
- `src/phase5_presentation_experience`

This implementation follows `docs/phased-architecture.md` and includes:
- Results renderer (cards/list/table view model)
- Explanation viewer data in each recommendation item
- Optional comparison summary and quick filters
- Empty-state and error-state handling

## Files Added

- `src/phase5_presentation_experience/__init__.py`
- `src/phase5_presentation_experience/schemas.py`
- `src/phase5_presentation_experience/service.py`
- `src/phase5_presentation_experience/api.py`
- `run_phase5.py`

## Input

`PresentationRequest`:
- `recommendation_response` (Phase 4 output)
- `view_mode` (`cards`, `list`, `table`)
- `filters`:
  - `min_match_score`
  - `max_cost_for_two`
  - `search_text`
- `include_comparison_summary` (boolean)

## Output

`RecommendationView`:
- `view_mode`
- `headline`
- `comparison_summary`
- `items` (UI-ready recommendation cards/rows)
- `empty_state` (if no results after filters)
- `error_state` (if rendering fails)

## Quick Filter Behavior

- Removes items below `min_match_score`
- Removes items above `max_cost_for_two` (if set)
- Applies case-insensitive text search on title/subtitle

## UX States

- **Normal state:** items + optional comparison summary
- **Empty state:** suggestion list to relax filters
- **Error state:** recovery hint for retry/regenerate

## Run

1. Start API:
   - `py run_phase5.py`
2. Open docs:
   - `http://localhost:8003/docs`

