# Solar Power Generation Prediction (Regression)

**Interface:** Streamlit ML Dashboard + CLI Pipeline  
**Author:** Akshay Budarapu

## Overview
Leakage-free regression pipeline on `solarpowergeneration.csv` (4,213 rows, 20 weather/solar-angle features) comparing Linear Regression vs. Ridge Regression (and Random Forest with `scikit-learn`). Executed Linear Regression metrics: Test MAE `391.79 kW`, Test RMSE `507.53 kW`, Test R² `0.7180`.

## Screenshot / Visual Output
![Executed Pipeline Chart: Actual vs. Predicted & Residuals](screenshots/actual_vs_predicted_and_residuals.png)

![actual_vs_predicted.png](screenshots/actual_vs_predicted.png)
![actual_vs_predicted_and_residuals.png](screenshots/actual_vs_predicted_and_residuals.png)
![target_distribution.png](screenshots/target_distribution.png)

## Installation
```bash
cd projects/09-solar-power-generation-prediction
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
- 1/1 unit test + `main.py` pipeline pass via `numpy-ols-fallback` (`scikit-learn` & `streamlit` not pre-installed in offline sandbox; metrics match original notebook). Experimental model only.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
