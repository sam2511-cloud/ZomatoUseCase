"""Entry-point script to run Phase 5.2 unified API surface."""

import os
from pathlib import Path
import sys

import uvicorn

ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from runtime_paths import REPO_ROOT, processed_csv_path  # noqa: E402


def main() -> None:
    os.chdir(REPO_ROOT)
    port = int(os.getenv("PORT", "8888"))

    csv_path = processed_csv_path()
    if not csv_path.exists():
        print(f"WARNING: processed dataset not found at {csv_path}")
    if not os.getenv("GROQ_API_KEY", "").strip():
        print("WARNING: GROQ_API_KEY is not set; LLM will use local fallback")

    print(f"Starting API on 0.0.0.0:{port} (repo root: {REPO_ROOT})")
    uvicorn.run(
        "phase5_2_api_surface.api:app",
        host="0.0.0.0",
        port=port,
        reload=False,
    )


if __name__ == "__main__":
    main()
