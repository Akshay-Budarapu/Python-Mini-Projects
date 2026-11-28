"""CLI entry point for the OOP Banking Management System."""

from __future__ import annotations

import argparse
from pathlib import Path

from src.bank import BankingService

DEMO_DB = Path(__file__).parent / "outputs" / "demo_banking.db"


def run_demo() -> None:
    if DEMO_DB.exists():
        DEMO_DB.unlink()
    with BankingService(DEMO_DB) as svc:
        svc.seed_demo_data()
        print("=== OOP Banking Management System (Demo Mode) ===")
        print("Summary:", svc.summary())
        print()
        print(svc.format_statement("ACC-1001"))


def main() -> None:
    parser = argparse.ArgumentParser(description="OOP Banking Management System CLI")
    parser.add_argument("--demo", action="store_true", help="Run a non-interactive demo")
    parser.add_argument("--statement", type=str, help="Print statement for an account number")
    args = parser.parse_args()
    if args.demo or not args.statement:
        run_demo()
    else:
        db = Path(__file__).parent / "data" / "banking.db"
        with BankingService(db) as svc:
            print(svc.format_statement(args.statement))


if __name__ == "__main__":
    main()
