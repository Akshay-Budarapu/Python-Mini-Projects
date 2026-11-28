"""CLI entry point for Student Information Management System."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.database import StudentDatabase

BASE = Path(__file__).parent


def run_demo() -> None:
    db_path = BASE / "outputs" / "demo_students.db"
    if db_path.exists():
        db_path.unlink()
    with StudentDatabase("sqlite", db_path) as db:
        db.seed_demo_data()
        pdf = db.generate_pdf_report(BASE / "outputs" / "student_report.pdf")
        bkp = db.backup_sqlite(BASE / "outputs" / "students_backup.db")
        print("=== Student Information Management System (Demo Mode) ===")
        print("Summary:", json.dumps(db.summary(), indent=2))
        print(f"PDF Report: {pdf.name} | Backup: {bkp.name}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Student Database Manager")
    parser.add_argument("--demo", action="store_true", help="Run SQLite demo with PDF report & backup")
    parser.add_argument("--gui", action="store_true", help="Launch legacy Tkinter form")
    args = parser.parse_args()
    if args.gui:
        from src.gui import launch_gui
        launch_gui("sqlite")
    else:
        run_demo()
