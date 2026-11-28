"""Full-repository general security & privacy scanner for Python-Mini-Projects.

Scans root files, projects/, scripts/, docs/, .github/, learning-archive/, and
shared-resources/ across source, data, config, documentation, and Jupyter
notebook files (both cells and saved outputs).

Uses general detection patterns only — contains no hardcoded personal data and
never prints matched sensitive values in output.
"""

from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path
from typing import List, Tuple

ROOT = Path(__file__).resolve().parents[1]
SKIP_DIRS = {".git", ".venv", "venv", "__pycache__", ".ipynb_checkpoints", ".pytest_cache"}
TEXT_EXTS = {
    ".py", ".md", ".txt", ".csv", ".sql", ".xml", ".json", ".yaml", ".yml",
    ".toml", ".ini", ".cfg", ".html", ".css", ".js", ".example", ".sh",
}

PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    ("Hardcoded Windows User Path", re.compile(r"C:\\+Users\\+", re.IGNORECASE)),
    ("Likely Mobile Phone Number", re.compile(r"(?<![\d/\\])[6-9]\d{9}(?!\d|\.py\b)")),
    (
        "Non-Demo UPI Payment Identifier",
        re.compile(r"upi://pay\?pa=(?!demo[-_a-z0-9]*@upi)[A-Za-z0-9._-]+@[A-Za-z0-9._-]+", re.IGNORECASE),
    ),
    (
        "Hardcoded Password Assignment",
        re.compile(
            r'\b(?:db_?password|passwd|password|secret_?key)\s*=\s*["\x27]'
            r'(?!<|your_|demo|local-|pass\d|secret\d|wrong\d|bad\d)[^"\x27]{4,}["\x27]',
            re.IGNORECASE,
        ),
    ),
    ("Private Key Material", re.compile(r"BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY")),
    ("Potential GitHub Token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("Potential AWS Access Key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Potential Secret API Key", re.compile(r"\bsk-[A-Za-z0-9]{20,}\b")),
]


def scan_lines(rel_path: str, text: str, findings: List[Tuple[str, str, str]]) -> None:
    is_csv = rel_path.lower().endswith(".csv")
    for line_no, line in enumerate(text.splitlines(), start=1):
        for rule_name, regex in PATTERNS:
            # Skip numeric-only phone heuristic inside tabular numeric CSV columns (e.g. NBA salaries)
            if is_csv and rule_name == "Likely Mobile Phone Number":
                continue
            if regex.search(line):
                findings.append((rel_path, f"line {line_no}", rule_name))


def scan_notebook(rel_path: str, nb_path: Path, findings: List[Tuple[str, str, str]]) -> None:
    try:
        nb = json.loads(nb_path.read_text(encoding="utf-8", errors="ignore"))
    except json.JSONDecodeError:
        findings.append((rel_path, "file", "Invalid notebook JSON"))
        return

    for idx, cell in enumerate(nb.get("cells", [])):
        ctype = cell.get("cell_type", "unknown")
        src = "".join(cell.get("source", []))
        for rule_name, regex in PATTERNS:
            if regex.search(src):
                findings.append((rel_path, f"cell {idx} ({ctype})", rule_name))
        for oidx, out in enumerate(cell.get("outputs", [])):
            blob = json.dumps(out)
            for rule_name, regex in PATTERNS:
                if regex.search(blob):
                    findings.append((rel_path, f"cell {idx} output {oidx}", rule_name))


def main() -> int:
    findings: List[Tuple[str, str, str]] = []
    scanned_files = 0

    tracked_result = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=ROOT,
        capture_output=True,
        check=True,
    )
    tracked_files = {
        item.decode("utf-8")
        for item in tracked_result.stdout.split(b"\0")
        if item
    }

    for path in sorted(ROOT.rglob("*")):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue

        rel = str(path.relative_to(ROOT)).replace("\\", "/")
        if rel == "scripts/security_scan.py":
            continue

        if path.name in (".env", ".env.local"):
            findings.append((rel, "file", "Committed .env secret file"))
            continue
        if path.name.lower() == "qr.jpeg":
            findings.append((rel, "file", "Private payment QR image present in public package"))
            continue
        if path.suffix.lower() in (".db", ".sqlite", ".sqlite3"):
            if rel in tracked_files:
                findings.append((rel, "file", "Committed SQLite database file"))
            continue

        if path.suffix.lower() == ".ipynb":
            scanned_files += 1
            scan_notebook(rel, path, findings)
        elif path.suffix.lower() in TEXT_EXTS:
            scanned_files += 1
            scan_lines(rel, path.read_text(encoding="utf-8", errors="ignore"), findings)

    if findings:
        print(f"SECURITY SCAN FAILED ({len(findings)} finding(s) across {scanned_files} scanned files):")
        for rel, loc, rule in findings:
            print(f"  - {rel} [{loc}]: {rule}")
        return 1

    print(f"SECURITY SCAN PASSED: 0 findings across {scanned_files} scanned files (entire repository).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
