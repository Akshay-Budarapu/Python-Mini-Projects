# Workspace CLI File Manager & Storage Explorer

**Interface:** CLI-First Utility + FastAPI Web Explorer  
**Author:** Akshay Budarapu

## Overview
Sandboxed `pathlib` file manager preventing path traversal and silent overwrites. Features recursive directory browsing, search/filter, SHA-256 duplicate detection, file categorization, storage analytics, dry-run batch renaming, safe UTF-8 preview, ZIP backup/restore, and JSONL operation audit logs.

## Screenshot / Visual Output
![Live Workspace Storage Analytics & Duplicate Explorer](screenshots/dashboard.png)



## Installation
```bash
cd projects/02-cli-file-manager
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
- 5/5 unit tests pass. CLI is the primary interface; web explorer provides visual storage & duplicate inspection.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
