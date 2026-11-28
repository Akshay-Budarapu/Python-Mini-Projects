"""Run all 11 project test suites independently (uses pytest if available, else unittest)."""

from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS_DIR = ROOT / "projects"


def main() -> int:
    use_pytest = importlib.util.find_spec("pytest") is not None
    runner = "pytest" if use_pytest else "unittest"
    print(f"Running all project test suites using: {runner}\n")

    failed = []
    for pdir in sorted(p for p in PROJECTS_DIR.iterdir() if p.is_dir()):
        cmd = (
            [sys.executable, "-m", "pytest", "-q"]
            if use_pytest
            else [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"]
        )
        res = subprocess.run(cmd, cwd=str(pdir), capture_output=True, text=True)
        status = "PASS" if res.returncode == 0 else "FAIL"
        summary_lines = [line for line in (res.stdout + "\n" + res.stderr).splitlines() if line.strip()]
        tail = summary_lines[-1] if summary_lines else ""
        print(f"[{status}] {pdir.name:<42} {tail}")
        if res.returncode != 0:
            failed.append(pdir.name)
            print(res.stdout)
            print(res.stderr)

    print(f"\nCompleted: {11 - len(failed)}/11 projects passed.")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
