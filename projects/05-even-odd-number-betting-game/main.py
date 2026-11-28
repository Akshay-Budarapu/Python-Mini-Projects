"""CLI & Desktop entry point for Even-Odd & Number Arcade."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.engine import GameService

BASE = Path(__file__).parent


def run_demo() -> None:
    db = BASE / "outputs" / "demo_game.db"
    if db.exists():
        db.unlink()
    with GameService(db, seed=42) as svc:
        svc.seed_demo_data()
        print("=== Even-Odd & Number Arcade (Demo Mode) ===")
        for row in svc.leaderboard():
            print(f"  {row['username']:<10} Coins={row['balance']:<5} W/L={row['wins']}/{row['losses']} Badges={row['achievements']}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Even-Odd & Number Betting Game")
    parser.add_argument("--demo", action="store_true", help="Run non-interactive demo")
    parser.add_argument("--gui", action="store_true", help="Launch legacy Tkinter GUI")
    args = parser.parse_args()
    if args.gui:
        from src.gui import launch_gui
        launch_gui()
    else:
        run_demo()
