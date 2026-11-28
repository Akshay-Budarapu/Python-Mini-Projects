# OOP Banking Management System

**Interface:** FastAPI Web Dashboard + CLI  
**Author:** Akshay Budarapu

## Overview
Persistent SQLite multi-account ledger with Savings/Checking account types, `Decimal` money arithmetic, salted SHA-256 authentication with 3-attempt lockout, atomic account-to-account transfers, monthly interest accrual, searchable ledger, and downloadable account statements.

## Screenshot / Visual Output
![Live Banking Management Dashboard (FastAPI + SQLite)](screenshots/dashboard.png)



## Installation
```bash
cd projects/01-oop-banking-system
pip install -r requirements.txt
```

## Run Instructions
```bash
# Primary Web / Dashboard Interface
uvicorn web_app:app --reload

# Headless CLI / Batch Execution
python main.py --demo

# Automated Tests (pytest or unittest)
pytest -v
# or without pytest:
python -m unittest discover -s tests -v
```

## Verification & Known Limitations
- 7/7 unit tests pass (`unittest` / `pytest` compatible). Educational portfolio app — not a real banking platform.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
