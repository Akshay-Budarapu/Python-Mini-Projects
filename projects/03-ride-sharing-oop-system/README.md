# Ride-Sharing Management System

**Interface:** FastAPI Web Console + CLI  
**Author:** Akshay Budarapu

## Overview
SQLite-backed simulated ride dispatch with OOP inheritance, masked phone numbers, vehicle fare tiers (Hatchback Rs. 15/km, Sedan Rs. 20/km, SUV Rs. 28/km + Rs. 30 base), explicit ride state machine (`IN_PROGRESS` -> `COMPLETED`/`CANCELLED`), 1–5 star driver ratings, driver fleet performance, and revenue analytics.

## Screenshot / Visual Output
![Live Ride-Sharing Operations Console](screenshots/dashboard.png)



## Installation
```bash
cd projects/03-ride-sharing-oop-system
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
- 3/3 unit tests pass. Simulated dispatch only — no live GPS or real ride-hailing integration.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
