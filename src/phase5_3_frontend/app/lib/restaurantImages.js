/**
 * Food-only images for recommendation cards.
 * Each restaurant gets a distinct image based on its name and rank.
 */

const FOOD_KEYWORDS = {
  truffles:
    "https://images.unsplash.com/photo-1568908516340-9c378cc0fe38?auto=format&fit=crop&w=800&q=80",
  "mainland china":
    "https://images.unsplash.com/photo-1498654896293-37aacf113fd9?auto=format&fit=crop&w=800&q=80",
  toscano:
    "https://images.unsplash.com/photo-1473093299877-956dd6436dec?auto=format&fit=crop&w=800&q=80",
  pizza:
    "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
  pasta:
    "https://images.unsplash.com/photo-1473093299877-956dd6436dec?auto=format&fit=crop&w=800&q=80",
  burger:
    "https://images.unsplash.com/photo-1568908516340-9c378cc0fe38?auto=format&fit=crop&w=800&q=80",
  "dim sum":
    "https://images.unsplash.com/photo-1498654896293-37aacf113fd9?auto=format&fit=crop&w=800&q=80",
  sushi:
    "https://images.unsplash.com/photo-1579584425558-c94689358b8f?auto=format&fit=crop&w=800&q=80",
  ramen:
    "https://images.unsplash.com/photo-1569718214665-61dd71a55e83?auto=format&fit=crop&w=800&q=80",
  biryani:
    "https://images.unsplash.com/photo-1563379091339-03246963d0a9?auto=format&fit=crop&w=800&q=80",
  dosa:
    "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?auto=format&fit=crop&w=800&q=80",
  kebab:
    "https://images.unsplash.com/photo-1529006557810-274dbced82a7?auto=format&fit=crop&w=800&q=80",
  taco:
    "https://images.unsplash.com/photo-1565299582463-ac461f0972d1?auto=format&fit=crop&w=800&q=80",
  steak:
    "https://images.unsplash.com/photo-1600891964092-4316c288032e?auto=format&fit=crop&w=800&q=80",
  seafood:
    "https://images.unsplash.com/photo-1519708221063-a0886d63cb94?auto=format&fit=crop&w=800&q=80",
  dessert:
    "https://images.unsplash.com/photo-1551024506-0bccd8281e8f?auto=format&fit=crop&w=800&q=80",
  coffee:
    "https://images.unsplash.com/photo-1495474472287-644eb8bd582e?auto=format&fit=crop&w=800&q=80",
  momo:
    "https://images.unsplash.com/photo-1498654896293-37aacf113fd9?auto=format&fit=crop&w=800&q=80",
  "fried rice":
    "https://images.unsplash.com/photo-1603133872878-684f208fb274?auto=format&fit=crop&w=800&q=80",
  curry:
    "https://images.unsplash.com/photo-1588166524941-34670867264c?auto=format&fit=crop&w=800&q=80",
};

/** Distinct food photos — one assigned per restaurant via hash. */
const FOOD_POOL = [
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
];

const SORTED_KEYWORDS = Object.entries(FOOD_KEYWORDS).sort(
  ([a], [b]) => b.length - a.length
);

function hashString(str) {
  let hash = 0;
  for (let i = 0; i < str.length; i += 1) {
    hash = (hash * 31 + str.charCodeAt(i)) >>> 0;
  }
  return hash;
}

/** Match only restaurant-specific text (name / explanation), not shared user cuisine. */
function matchRestaurantKeywords(title, explanation) {
  const text = [title, explanation].filter(Boolean).join(" ").toLowerCase();
  if (!text) return null;

  for (const [keyword, url] of SORTED_KEYWORDS) {
    if (text.includes(keyword)) return url;
  }
  return null;
}

function pickFromPool(title, rank = 0) {
  const seed = `${title || "restaurant"}::${rank}`;
  const index = hashString(seed) % FOOD_POOL.length;
  return FOOD_POOL[index];
}

/**
 * Assign a unique food image to each item in a recommendation list.
 * Guarantees no duplicate images within the same results batch.
 */
export function buildRestaurantImageMap(items = []) {
  const map = new Map();
  const used = new Set();

  items.forEach((item, index) => {
    const rank = item.rank ?? index + 1;
    const keywordMatch = matchRestaurantKeywords(item.title, item.explanation);

    if (keywordMatch && !used.has(keywordMatch)) {
      map.set(rank, keywordMatch);
      used.add(keywordMatch);
      return;
    }

    const start = hashString(`${item.title}::${rank}`) % FOOD_POOL.length;
    for (let i = 0; i < FOOD_POOL.length; i += 1) {
      const candidate = FOOD_POOL[(start + i) % FOOD_POOL.length];
      if (!used.has(candidate)) {
        map.set(rank, candidate);
        used.add(candidate);
        return;
      }
    }

    map.set(rank, FOOD_POOL[index % FOOD_POOL.length]);
  });

  return map;
}

/**
 * Resolve a unique food image for each restaurant card.
 * @param {string} title - Restaurant name
 * @param {string} [subtitle] - Location or tag line
 * @param {string} [explanation] - AI explanation
 * @param {number} [rank] - Recommendation rank (ensures unique images per card)
 */
export function restaurantImageSrc(
  title,
  subtitle = "",
  explanation = "",
  rank = 0
) {
  return matchRestaurantKeywords(title, explanation) || pickFromPool(title, rank);
}

export const UI_REFERENCE = "/screen.png";
