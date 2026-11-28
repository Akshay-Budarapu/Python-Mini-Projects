# Student Information Management Portal

**Interface:** FastAPI Web Portal + CLI + Legacy Tkinter  
**Author:** Akshay Budarapu

## Overview
SQLite (default) and env-configured MySQL compatible student information system with duplicate-protected student profiles, courses, attendance tracking (`PRESENT`/`ABSENT`/`LATE`), gradebook & performance analytics, CSV import/export, ReportLab PDF report generation, and SQLite database backup.

## Screenshot / Visual Output
![Live Academic Management Portal](screenshots/dashboard.png)



## Installation
```bash
cd projects/06-student-database-manager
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
- 2/2 unit tests pass on SQLite (including PDF generation & backup). Live MySQL server and Tkinter GUI were not executed in the offline sandbox.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
