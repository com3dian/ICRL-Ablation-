"""Run custom ScienceWorld conditions with the shared ablation runner."""

import sys
from pathlib import Path

if not __package__:
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from ablation.run import main


if __name__ == "__main__":
    main(custom_sciworld=True)
