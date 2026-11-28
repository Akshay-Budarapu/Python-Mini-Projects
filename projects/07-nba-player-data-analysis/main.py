"""CLI entry point for NBA Player Data Analysis."""

from __future__ import annotations

import json
from pathlib import Path

from src.analysis import run_pipeline

BASE = Path(__file__).parent


def main() -> None:
    summary = run_pipeline(BASE / "data" / "nba.csv", BASE / "outputs")
    print("=== NBA Player Data Analysis Summary ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
