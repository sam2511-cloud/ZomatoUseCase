"""Phase 10 Streamlit app – DineWise restaurant recommendations.

Run locally:
    streamlit run streamlit_app.py

Deploy on Streamlit Community Cloud with main file: streamlit_app.py
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

# Local .env support (optional; Streamlit Cloud uses st.secrets instead)
try:
    from dotenv import load_dotenv

    load_dotenv(ROOT / "src" / ".env")
    load_dotenv(ROOT / ".env")
except ImportError:
    pass


def _apply_streamlit_secrets() -> None:
    """Mirror Streamlit Cloud secrets into os.environ for Groq connector."""
    if not hasattr(st, "secrets"):
        return
    for key in ("GROQ_API_KEY", "GROQ_MODEL", "PHASE4_LLM_MODE", "API_BASE_URL"):
        if key in st.secrets:
            os.environ[key] = str(st.secrets[key])


_apply_streamlit_secrets()

import pandas as pd  # noqa: E402
import requests  # noqa: E402

from phase2_user_interaction.schemas import BudgetTier  # noqa: E402
from phase5_1_backend_architecture.schemas import UnifiedRecommendationRequest  # noqa: E402
from phase5_1_backend_architecture.service import PipelineOrchestrator  # noqa: E402
from phase5_presentation_experience.schemas import QuickFilters, ViewMode  # noqa: E402
from phase10_streamlit.images import build_image_map  # noqa: E402

PROCESSED_CSV = ROOT / "data" / "processed" / "restaurants_cleaned.csv"
MATCH_OPTIONS = {
    "Any match": 0.0,
    "Good (50%+)": 0.5,
    "Strong (65%+)": 0.65,
    "High Match (80%+)": 0.8,
}
BUDGET_LABELS = {
    "Budget Friendly (₹0 – ₹700)": BudgetTier.low,
    "Mid Range (₹700 – ₹1,800)": BudgetTier.medium,
    "Fine Dining (₹1,800+)": BudgetTier.high,
}


@st.cache_data(show_spinner=False)
def load_processed_dataset(path: str) -> pd.DataFrame:
    """Cache processed restaurant data for session (Phase 3 input)."""
    csv_path = Path(path)
    if not csv_path.is_file():
        return pd.DataFrame()
    return pd.read_csv(csv_path)


@st.cache_resource(show_spinner=False)
def get_orchestrator(csv_path: str) -> PipelineOrchestrator:
    """Singleton pipeline orchestrator (Phases 2–5 in-process)."""
    return PipelineOrchestrator(processed_csv_path=Path(csv_path))


def _use_remote_api() -> bool:
    return bool(os.environ.get("API_BASE_URL", "").strip())


def run_pipeline(request: UnifiedRecommendationRequest):
    """In-process pipeline or remote Phase 5.2 gateway."""
    if _use_remote_api():
        base = os.environ["API_BASE_URL"].rstrip("/")
        payload = request.model_dump(mode="json")
        response = requests.post(f"{base}/recommend", json=payload, timeout=120)
        response.raise_for_status()
        from phase5_1_backend_architecture.schemas import UnifiedRecommendationResponse

        return UnifiedRecommendationResponse.model_validate(response.json())

    orchestrator = get_orchestrator(str(PROCESSED_CSV))
    return orchestrator.run(request)


def _init_session_state() -> None:
    defaults = {
        "preferences": None,
        "response": None,
        "view_mode": ViewMode.cards.value,
        "min_match_label": "Any match",
        "max_cost_for_two": "",
        "search_text": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def _build_request() -> UnifiedRecommendationRequest | None:
    prefs = st.session_state.preferences
    if not prefs:
        return None

    min_match_score = MATCH_OPTIONS[st.session_state.min_match_label]
    max_cost_raw = st.session_state.max_cost_for_two
    max_cost = float(max_cost_raw) if str(max_cost_raw).strip() else None

    view_mode = ViewMode(st.session_state.view_mode)

    return UnifiedRecommendationRequest(
        location=prefs["location"],
        budget=BudgetTier(prefs["budget"]),
        cuisine=prefs["cuisine"],
        minimum_rating=float(prefs["minimum_rating"]),
        additional_preferences=prefs.get("additional_preferences") or "",
        view_mode=view_mode,
        filters=QuickFilters(
            min_match_score=min_match_score,
            max_cost_for_two=max_cost,
            search_text=st.session_state.search_text or "",
        ),
        include_comparison_summary=True,
    )


def _render_sidebar() -> bool:
    """Render preference form; return True when user submits a new search."""
    st.sidebar.header("Your preferences")
    st.sidebar.caption("DineWise ranks restaurants using your dining signals.")

    with st.sidebar.form("preference_form"):
        location = st.text_input("Location", placeholder="e.g. Bangalore, Mumbai")
        cuisine = st.text_input("Cuisine", placeholder="e.g. Italian, North Indian")
        budget_label = st.selectbox(
            "Budget",
            options=list(BUDGET_LABELS.keys()),
            index=1,
        )
        minimum_rating = st.slider("Minimum rating", 0.0, 5.0, 3.5, 0.5)
        additional = st.text_input(
            "Additional preferences",
            placeholder="e.g. rooftop, family-friendly",
        )
        submitted = st.form_submit_button("Get recommendations", type="primary")

    if submitted:
        if len(location.strip()) < 2 or len(cuisine.strip()) < 2:
            st.sidebar.error("Location and cuisine are required (min 2 characters).")
            return False
        st.session_state.preferences = {
            "location": location.strip(),
            "cuisine": cuisine.strip(),
            "budget": BUDGET_LABELS[budget_label].value,
            "minimum_rating": minimum_rating,
            "additional_preferences": additional.strip(),
        }
        return True

    return False


def _render_filters() -> bool:
    """Quick filters bar; return True when filters changed and should refetch."""
    previous = (
        st.session_state.min_match_label,
        st.session_state.max_cost_for_two,
        st.session_state.search_text,
    )

    st.subheader("Quick filters")
    cols = st.columns([1, 1, 2])

    with cols[0]:
        min_label = st.selectbox(
            "Match score",
            options=list(MATCH_OPTIONS.keys()),
            index=list(MATCH_OPTIONS.keys()).index(st.session_state.min_match_label),
        )
    with cols[1]:
        max_cost = st.text_input(
            "Max ₹ for two",
            value=st.session_state.max_cost_for_two,
            placeholder="e.g. 2000",
        )
    with cols[2]:
        search = st.text_input(
            "Search results",
            value=st.session_state.search_text,
            placeholder="Search by name or dish…",
        )

    st.session_state.min_match_label = min_label
    st.session_state.max_cost_for_two = max_cost
    st.session_state.search_text = search

    current = (min_label, max_cost, search)
    return current != previous and st.session_state.preferences is not None


def _render_card(item, image_url: str) -> None:
    st.image(image_url, use_container_width=True)
    st.markdown(f"### {item.title}")
    st.caption(
        f"{item.subtitle} · ₹{item.estimated_cost_for_two:,.0f} for two"
    )
    m1, m2 = st.columns(2)
    m1.metric("Match", f"{round(item.match_score * 100)}%")
    m2.metric("Rating", f"{item.rating:.1f} ★")
    st.info(item.explanation)


def _render_list_item(item, image_url: str) -> None:
    col_img, col_body = st.columns([1, 3])
    with col_img:
        st.image(image_url, use_container_width=True)
    with col_body:
        st.markdown(f"**{item.title}** — {round(item.match_score * 100)}% match")
        st.caption(
            f"{item.subtitle} · ₹{item.estimated_cost_for_two:,.0f} for two · ★ {item.rating:.1f}"
        )
        st.write(item.explanation)


def _render_results() -> None:
    response = st.session_state.response
    if response is None:
        st.info("Set your preferences in the sidebar and click **Get recommendations**.")
        return

    view = response.view

    if view.error_state:
        st.error(f"**{view.error_state.title}** — {view.error_state.message}")
        st.warning(view.error_state.action_hint)
        return

    head_left, head_right = st.columns([3, 1])
    with head_left:
        st.title(view.headline)
        st.caption("Curated by DineWise AI based on your preferences")
    with head_right:
        st.session_state.view_mode = st.radio(
            "View",
            options=["cards", "list"],
            horizontal=True,
            label_visibility="collapsed",
        )

    if view.comparison_summary:
        st.markdown(f"🤖 {view.comparison_summary}")

    filters_changed = _render_filters()
    if filters_changed and st.session_state.preferences:
        request = _build_request()
        if request:
            with st.spinner("Applying filters…"):
                st.session_state.response = run_pipeline(request)
            view = st.session_state.response.view

    if view.empty_state:
        st.warning(f"**{view.empty_state.title}**")
        st.write(view.empty_state.message)
        for tip in view.empty_state.suggestions:
            st.markdown(f"- {tip}")
        return

    if not view.items:
        st.warning("No recommendations to display.")
        return

    image_map = build_image_map(view.items)

    if st.session_state.view_mode == "list":
        for item in view.items:
            with st.container(border=True):
                _render_list_item(item, image_map[item.rank])
    else:
        columns = st.columns(min(len(view.items), 3))
        for index, item in enumerate(view.items):
            with columns[index % len(columns)]:
                with st.container(border=True):
                    _render_card(item, image_map[item.rank])

    with st.expander("Pipeline stages"):
        for stage in response.stage_statuses:
            icon = "✅" if stage.success else "❌"
            st.write(f"{icon} **{stage.phase}** — {stage.detail}")


def main() -> None:
    st.set_page_config(
        page_title="DineWise",
        page_icon="🍽️",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    _init_session_state()
    _apply_streamlit_secrets()

    st.markdown(
        """
        <style>
        .stApp { background-color: #faf7f5; }
        h1, h2, h3 { color: #1c1c1c; }
        </style>
        """,
        unsafe_allow_html=True,
    )

    st.title("DineWise")
    st.caption("AI-powered restaurant recommendations")

    dataset = load_processed_dataset(str(PROCESSED_CSV))
    if dataset.empty:
        st.error(
            f"Processed dataset not found at `{PROCESSED_CSV}`. "
            "Run Phase 1 (`py run_phase1.py`) to generate it."
        )
    else:
        st.sidebar.caption(f"📊 {len(dataset):,} restaurants loaded")

    if _use_remote_api():
        st.sidebar.caption(f"🌐 Remote API: {os.environ['API_BASE_URL']}")
    else:
        st.sidebar.caption("⚡ In-process pipeline (Phases 2–5)")

    new_search = _render_sidebar()
    if new_search:
        request = _build_request()
        if request:
            with st.spinner("Finding the best matches for you…"):
                try:
                    st.session_state.response = run_pipeline(request)
                except requests.RequestException as exc:
                    st.session_state.response = None
                    st.error(f"Could not reach remote API: {exc}")
                except Exception as exc:
                    st.session_state.response = None
                    st.error(f"Pipeline error: {exc}")

    _render_results()

    st.divider()
    st.caption("Powered by AI · Data from curated restaurant dataset · Phase 10 Streamlit")


if __name__ == "__main__":
    main()
