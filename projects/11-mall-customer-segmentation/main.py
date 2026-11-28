"""CLI entry point for Mall Customer Segmentation."""

from __future__ import annotations

import json
from pathlib import Path

from src.model import run_segmentation

BASE = Path(__file__).parent


def main() -> None:
    report = run_segmentation(
        BASE / "data" / "Mall_Customers.csv", BASE / "outputs", n_clusters=5
    )
    print("=== Mall Customer Segmentation Report ===")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
