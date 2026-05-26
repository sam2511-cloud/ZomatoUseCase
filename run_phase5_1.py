"""Entry-point script to run Phase 5.1 unified backend gateway."""

from pathlib import Path
import sys

import uvicorn


ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))


def main() -> None:
    uvicorn.run(
        "phase5_1_backend_architecture.api:app",
        host="0.0.0.0",
        port=8080,
        reload=False,
    )


if __name__ == "__main__":
    main()
