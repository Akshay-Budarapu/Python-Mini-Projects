"""CLI entry point for the Ride-Sharing Management System."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.ride_sharing import RidePlatform

DEMO_DB = Path(__file__).parent / "outputs" / "demo_rides.db"


def run_demo() -> None:
    if DEMO_DB.exists():
        DEMO_DB.unlink()
    with RidePlatform(DEMO_DB) as rp:
        rp.seed_demo_data()
        print("=== Ride-Sharing Management System (Demo Mode) ===")
        print("Analytics:", json.dumps(rp.analytics(), indent=2))
        print("Rides:")
        for r in rp.list_rides():
            print(f"  #{r.ride_id} | {r.rider_name} with {r.driver_name} | {r.pickup}->{r.dropoff} | Rs.{r.fare:.2f} | {r.status}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Ride-Sharing Management System CLI")
    parser.add_argument("--demo", action="store_true", help="Run non-interactive demo")
    parser.parse_args()
    run_demo()
