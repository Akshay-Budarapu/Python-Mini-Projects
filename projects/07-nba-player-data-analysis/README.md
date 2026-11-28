# NBA Player Roster & Salary Analytics

**Interface:** Streamlit Dashboard + CLI Pipeline  
**Author:** Akshay Budarapu

## Overview
Cleans `nba.csv` (458 raw -> 457 valid rows, 104 missing cells resolved via mean salary imputation), computes team/position/college aggregations, and provides an interactive Streamlit dashboard (`app.py`) with player explorer, head-to-head comparison, and CSV download. Historical dataset values only.

## Screenshot / Visual Output
![Executed Pipeline Chart: Top 10 NBA Teams by Payroll](screenshots/top10_team_payroll.png)

![salary_by_position.png](screenshots/salary_by_position.png)
![top10_colleges.png](screenshots/top10_colleges.png)
![top10_team_payroll.png](screenshots/top10_team_payroll.png)

## Installation
```bash
cd projects/07-nba-player-data-analysis
pip install -r requirements.txt
```

## Run Instructions
```bash
# Primary Web / Dashboard Interface
streamlit run app.py

# Headless CLI / Batch Execution
python main.py

# Automated Tests (pytest or unittest)
pytest -v
# or without pytest:
python -m unittest discover -s tests -v
```

## Verification & Known Limitations
- 2/2 unit tests + `main.py` pipeline pass; 3 PNG charts verified. Streamlit `app.py` syntax-verified (`streamlit` not pre-installed in offline sandbox).
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
