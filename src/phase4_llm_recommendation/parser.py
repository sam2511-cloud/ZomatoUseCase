"""Response parsing for phase 4."""

from __future__ import annotations

import json
import re


def parse_llm_output(raw_text: str) -> dict:
    """Parse raw LLM text into normalized dictionary."""
    try:
        parsed = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        match = re.search(r"\{[\s\S]*\}", raw_text)
        if not match:
            raise ValueError("LLM output is not valid JSON.") from exc
        try:
            parsed = json.loads(match.group(0))
        except json.JSONDecodeError as nested_exc:
            raise ValueError("LLM output is not valid JSON.") from nested_exc

    if not isinstance(parsed, dict):
        raise ValueError("LLM output must be a JSON object.")

    if "recommendations" not in parsed or not isinstance(parsed["recommendations"], list):
        raise ValueError("LLM output missing recommendations list.")

    if "summary" not in parsed:
        parsed["summary"] = "Recommendations generated."

    return parsed

