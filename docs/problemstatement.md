# Problem Statement: AI-Powered Restaurant Recommendation System (Zomato Use Case)

Build an intelligent restaurant recommendation application inspired by Zomato.  
The system should combine structured restaurant data with an LLM to generate personalized, explainable, and user-friendly suggestions.

## Objective

Design and implement an application that:
- accepts user preferences such as location, budget, cuisine, and minimum rating;
- uses a real-world restaurant dataset;
- applies an LLM to generate ranked, natural-language recommendations; and
- presents recommendations in a clear and useful format.

## Data Source

Use the Zomato dataset from Hugging Face:  
<https://huggingface.co/datasets/ManikaSaini/zomato-restaurant-recommendation>

Extract and preprocess relevant fields, including:
- restaurant name
- location
- cuisine
- average cost
- rating
- other useful metadata

## Functional Workflow

### 1) Data Ingestion and Preparation
- Load the dataset.
- Clean missing, inconsistent, or noisy values.
- Standardize fields needed for filtering and ranking.

### 2) User Preference Collection
Collect user input for:
- location (for example: Delhi, Bangalore)
- budget range (low, medium, high)
- preferred cuisine (for example: Italian, Chinese)
- minimum acceptable rating
- optional constraints (for example: family-friendly, quick service)

### 3) Filtering and Prompt Construction
- Filter restaurants using structured user constraints.
- Convert filtered records into a concise, structured context.
- Build a prompt that enables the LLM to compare, rank, and justify options.

### 4) Recommendation Generation
Use the LLM to:
- rank the best-matching restaurants;
- explain why each option matches the user’s preferences; and
- optionally provide a short comparative summary of the top choices.

### 5) Result Presentation
Display top recommendations with:
- restaurant name
- cuisine
- rating
- estimated cost
- AI-generated explanation

## Architecture Document

The detailed phase-wise architecture is documented separately in:
- `docs/phased-architecture.md`

## Frontend UI Design (Google Stitch)

Copy-paste prompts for generating Next.js UI mockups in Google Stitch:
- `docs/google-stitch-ui-prompt.md`

## Edge Cases Document

Detailed implementation and testing edge cases are documented in:
- `docs/edge-cases.md`

## Expected Outcome

A working recommendation system that delivers personalized restaurant suggestions with clear reasoning, helping users make quicker and better dining decisions.
