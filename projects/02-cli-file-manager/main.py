"""CLI-First Entry Point for the Workspace File Manager."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from src.file_manager import WorkspaceFileManager

BASE = Path(__file__).parent


def run_demo() -> None:
    demo_root = BASE / "outputs" / "demo_workspace"
    log_file = BASE / "outputs" / "operations.jsonl"
    fm = WorkspaceFileManager(demo_root, log_path=log_file)

    fm.create_file("notes/todo.txt", "1. Audit archive\n2. Add tests\n3. Publish to GitHub\n", overwrite=True)
    fm.create_file("notes/todo_copy.txt", "1. Audit archive\n2. Add tests\n3. Publish to GitHub\n", overwrite=True)
    fm.create_file("reports/summary.md", "# Weekly Summary\nAll 11 projects verified.\n", overwrite=True)
    fm.create_file("scripts/helper.py", "print('hello from workspace')\n", overwrite=True)

    print("=== CLI File Manager (Demo Mode) ===")
    print("Storage Analytics:", json.dumps(fm.storage_analytics(), indent=2))
    print("Duplicate Groups:", json.dumps(fm.find_duplicates(), indent=2))
    print("Dry-Run Batch Rename (.txt -> archive_):", json.dumps(fm.batch_add_prefix(".txt", "archive_", dry_run=True), indent=2))
    bkp = fm.backup_workspace(BASE / "outputs" / "workspace_backup.zip")
    print(f"Backup archive created: {bkp.name}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Workspace CLI File Manager")
    parser.add_argument("--root", type=Path, default=BASE / "data", help="Workspace root directory")
    parser.add_argument("--demo", action="store_true", help="Run a non-interactive feature demonstration")
    parser.add_argument("--analytics", action="store_true", help="Print storage analytics JSON")
    parser.add_argument("--duplicates", action="store_true", help="Find SHA-256 duplicate files")
    parser.add_argument("--search", type=str, default="", help="Search filenames by substring")
    args = parser.parse_args()

    if args.demo:
        run_demo()
        return

    fm = WorkspaceFileManager(args.root, log_path=BASE / "outputs" / "operations.jsonl")
    if args.analytics:
        print(json.dumps(fm.storage_analytics(), indent=2))
    elif args.duplicates:
        print(json.dumps(fm.find_duplicates(), indent=2))
    elif args.search:
        matches = [f.__dict__ for f in fm.search(query=args.search)]
        print(json.dumps(matches, indent=2))
    else:
        for f in fm.browse():
            print(f"{f.category:<10} {f.size_bytes:>8} B  {f.rel_path}")


if __name__ == "__main__":
    main()
