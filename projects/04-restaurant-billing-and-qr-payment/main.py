"""CLI entry point for Akshay Restaurant POS & Billing System."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.billing import RestaurantPOS

BASE = Path(__file__).parent


def run_demo() -> None:
    db = BASE / "outputs" / "demo_restaurant.db"
    if db.exists():
        db.unlink()
    with RestaurantPOS(db) as pos:
        pos.seed_demo_orders()
        latest = pos.list_orders(1)[0]
        receipt = pos.format_receipt(latest)
        (BASE / "outputs" / "demo_receipt.txt").write_text(receipt + "\n", encoding="utf-8")
        print(receipt)
        print("\nSales Analytics:", json.dumps(pos.sales_analytics(), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Restaurant POS CLI")
    parser.add_argument("--demo", action="store_true", help="Run demo billing & analytics")
    parser.parse_args()
    run_demo()
