# Akshay Restaurant — POS & Billing System

**Interface:** FastAPI POS Web App + CLI  
**Author:** Akshay Budarapu

## Overview
20-item categorized menu with live inventory stock tracking, `Decimal` accounting, 18% GST, coupon codes (`WELCOME10`, `SAVE15`), persistent SQLite order history, itemized receipts, sales analytics, and safe env-configured UPI QR payment URI generation (never exposes personal UPI details; URI generation does not verify live payment).

## Screenshot / Visual Output
![Live Restaurant POS & Billing Dashboard](screenshots/dashboard.png)



## Installation
```bash
cd projects/04-restaurant-billing-and-qr-payment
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
- 4/4 unit tests pass. Optional `qrcode` package enables PNG QR rendering; defaults cleanly to standard UPI URI text.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
