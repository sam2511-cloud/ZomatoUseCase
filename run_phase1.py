"""Entry-point script to run Phase 1 pipeline."""

from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
SRC_DIR = ROOT / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from zomato_pipeline.phase1 import main


if __name__ == "__main__":
    main()

