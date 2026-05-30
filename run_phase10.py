"""Entry-point script to run Phase 10 Streamlit app."""

import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent
APP = ROOT / "streamlit_app.py"


def main() -> None:
    subprocess.run(
        [sys.executable, "-m", "streamlit", "run", str(APP), "--server.headless", "true"],
        cwd=str(ROOT),
        check=True,
    )


if __name__ == "__main__":
    main()
