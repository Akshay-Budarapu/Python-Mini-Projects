# Development Guide

## Prerequisites
- **Python 3.11+** (verified on Python 3.11.2; CI targets 3.11 and 3.12)
- `git`

## Installation (Reliable Single-Step Setup)
From the repository root:
```bash
python -m venv .venv
source .venv/bin/activate        # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Alternatively, install dependencies for a single project only:
```bash
pip install -r projects/09-solar-power-generation-prediction/requirements.txt
```

## Verification Commands (Run From Repository Root)
```bash
python -m compileall -q projects scripts
python scripts/security_scan.py
python scripts/run_all_tests.py
ruff check projects scripts
```
All project databases (`*.db`) are excluded from Git and auto-created cleanly on startup.
