# US Airline Flight Delay Insights (2003–2016)

**Interface:** Streamlit Dashboard + CLI Pipeline  
**Author:** Akshay Budarapu

## Overview
Analyzes 4,408 airport-month records (52.4M flights across 29 US airports, 77.78% on-time, 20.19% delayed) with delay-cause breakdowns, top delayed airports, seasonal/yearly trends, and an interactive Streamlit dashboard (`app.py`). Descriptive associations only (no causal claims).

## Screenshot / Visual Output
![Executed Pipeline Chart: Flight Delays by Cause](screenshots/delay_causes_breakdown.png)

![delay_causes_breakdown.png](screenshots/delay_causes_breakdown.png)
![top10_delayed_airports.png](screenshots/top10_delayed_airports.png)
![yearly_delay_rate_trend.png](screenshots/yearly_delay_rate_trend.png)

## Installation
```bash
cd projects/08-airline-flight-delay-analysis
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
- 2/2 unit tests + `main.py` pipeline pass; 3 PNG charts verified. Streamlit `app.py` syntax-verified.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
