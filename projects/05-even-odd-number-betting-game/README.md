# Even-Odd & Number Arcade (Virtual Coins)

**Interface:** FastAPI Browser Game + CLI + Legacy Tkinter  
**Author:** Akshay Budarapu

## Overview
Virtual-coin entertainment game with 3 modes (`even_odd` 2x, `high_low` 2x, `number_0_9` 10x), 3 difficulty tiers, persistent SQLite player profiles, unlockable achievements, global leaderboard, round history, and deterministic RNG seeding for testing. Virtual coins only — no real-money gambling.

## Screenshot / Visual Output
![Live Browser Arcade Interface](screenshots/dashboard.png)



## Installation
```bash
cd projects/05-even-odd-number-betting-game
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
- 3/3 unit tests pass. Legacy Tkinter GUI (`python main.py --gui`) preserved for desktop environments.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
