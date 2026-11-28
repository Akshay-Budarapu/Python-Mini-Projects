"""CLI entry point for Airline Flight Delay Analysis."""

from __future__ import annotations

import json
from pathlib import Path

from src.analysis import run_pipeline

BASE = Path(__file__).parent


def main() -> None:
    summary = run_pipeline(BASE / "data" / "airlines.csv", BASE / "outputs")
    print("=== Airline Flight Delay Analysis Summary ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
