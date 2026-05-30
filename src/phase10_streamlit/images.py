"""Phase 10 – food-only image helpers for Streamlit recommendation cards."""

from __future__ import annotations

FOOD_KEYWORDS: dict[str, str] = {
    "truffles": "https://images.unsplash.com/photo-1568908516340-9c378cc0fe38?auto=format&fit=crop&w=800&q=80",
    "mainland china": "https://images.unsplash.com/photo-1498654896293-37aacf113fd9?auto=format&fit=crop&w=800&q=80",
    "toscano": "https://images.unsplash.com/photo-1473093299877-956dd6436dec?auto=format&fit=crop&w=800&q=80",
    "pizza": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
    "pasta": "https://images.unsplash.com/photo-1473093299877-956dd6436dec?auto=format&fit=crop&w=800&q=80",
    "burger": "https://images.unsplash.com/photo-1568908516340-9c378cc0fe38?auto=format&fit=crop&w=800&q=80",
    "dim sum": "https://images.unsplash.com/photo-1498654896293-37aacf113fd9?auto=format&fit=crop&w=800&q=80",
    "sushi": "https://images.unsplash.com/photo-1579584425558-c94689358b8f?auto=format&fit=crop&w=800&q=80",
    "biryani": "https://images.unsplash.com/photo-1563379091339-03246963d0a9?auto=format&fit=crop&w=800&q=80",
    "dosa": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&w=800&q=80",
    "kebab": "https://images.unsplash.com/photo-1529006557810-274dbced82a7?auto=format&fit=crop&w=800&q=80",
    "taco": "https://images.unsplash.com/photo-1565299582463-ac461f0972d1?auto=format&fit=crop&w=800&q=80",
    "steak": "https://images.unsplash.com/photo-1600891964092-4316c288032e?auto=format&fit=crop&w=800&q=80",
    "seafood": "https://images.unsplash.com/photo-1519708221063-a0886d63cb94?auto=format&fit=crop&w=800&q=80",
    "curry": "https://images.unsplash.com/photo-1588166524941-34670867264c?auto=format&fit=crop&w=800&q=80",
    "fried rice": "https://images.unsplash.com/photo-1603133872878-684f208fb274?auto=format&fit=crop&w=800&q=80",
}

FOOD_POOL: list[str] = [
    "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1504674900247-087341687ea5?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1473093299877-956dd6436dec?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1498654896293-37aacf113fd9?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1585937421612-70a008356fbe?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1568908516340-9c378cc0fe38?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1579584425558-c94689358b8f?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1558030006-450675393462?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1519708221063-a0886d63cb94?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1569718214665-61dd71a55e83?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1588166524941-34670867264c?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1563379091339-03246963d0a9?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1529006557810-274dbced82a7?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1565299582463-ac461f0972d1?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1600891964092-4316c288032e?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1551024506-0bccd8281e8f?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1495474472287-644eb8bd582e?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1603133872878-684f208fb274?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1533089860892-a7c6f0a88666?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1476124369491-e7addf5db371?auto=format&fit=crop&w=800&q=80",
    "https://images.unsplash.com/photo-1559314809-0d155014e29e?auto=format&fit=crop&w=800&q=80",
]

_SORTED_KEYWORDS = sorted(FOOD_KEYWORDS.items(), key=lambda kv: len(kv[0]), reverse=True)


def _hash_string(value: str) -> int:
    result = 0
    for char in value:
        result = (result * 31 + ord(char)) & 0xFFFFFFFF
    return result


def _match_keywords(title: str, explanation: str) -> str | None:
    text = f"{title} {explanation}".lower()
    for keyword, url in _SORTED_KEYWORDS:
        if keyword in text:
            return url
    return None


def build_image_map(items: list) -> dict[int, str]:
    """Assign a unique food image URL to each recommendation item."""
    image_map: dict[int, str] = {}
    used: set[str] = set()

    for index, item in enumerate(items):
        rank = getattr(item, "rank", index + 1)
        title = getattr(item, "title", "")
        explanation = getattr(item, "explanation", "")

        keyword_match = _match_keywords(title, explanation)
        if keyword_match and keyword_match not in used:
            image_map[rank] = keyword_match
            used.add(keyword_match)
            continue

        start = _hash_string(f"{title}::{rank}") % len(FOOD_POOL)
        assigned = None
        for offset in range(len(FOOD_POOL)):
            candidate = FOOD_POOL[(start + offset) % len(FOOD_POOL)]
            if candidate not in used:
                assigned = candidate
                break
        if assigned is None:
            assigned = FOOD_POOL[index % len(FOOD_POOL)]

        image_map[rank] = assigned
        used.add(assigned)

    return image_map
