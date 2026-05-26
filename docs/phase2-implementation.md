# Phase 2 Implementation Guide (Separate Folder)

Phase 2 is implemented in a separate source folder:
- `src/phase2_user_interaction`

This module covers the **User Interaction Layer** from `docs/phased-architecture.md`:
- Input API
- Validation module
- Preference schema mapper

## Files Added

- `src/phase2_user_interaction/__init__.py`
- `src/phase2_user_interaction/schemas.py`
- `src/phase2_user_interaction/validation.py`
- `src/phase2_user_interaction/mapper.py`
- `src/phase2_user_interaction/api.py`
- `run_phase2.py`

## Input Schema

`UserPreferenceInput` fields:
- `location` (required string)
- `budget` (`low | medium | high`)
- `cuisine` (required string)
- `minimum_rating` (float, 0.0 to 5.0)
- `additional_preferences` (optional string)

Validation includes:
- required-field checks
- type checks
- range checks for rating
- whitespace normalization for text fields

## Output Schema

`StructuredPreference` produced by mapper:
- `location_raw`
- `location_normalized`
- `budget_tier`
- `budget_range` (derived from tier)
- `cuisine_raw`
- `cuisine_tokens`
- `minimum_rating`
- `additional_preferences` (tokenized list)

## API Endpoints

- `GET /health`
  - Returns service status.
- `POST /preferences/validate-and-map`
  - Validates user input and returns structured preference object.

## Run Instructions

1. Install dependencies:
   - `pip install -r requirements.txt`
2. Start Phase 2 API:
   - `python run_phase2.py`
3. Open docs:
   - `http://localhost:8000/docs`

