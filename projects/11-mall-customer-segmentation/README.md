# Mall Customer Segmentation (K-Means)

**Interface:** Streamlit ML Dashboard + CLI Pipeline  
**Author:** Akshay Budarapu

## Overview
Reproducible (`random_state=42`) K-Means clustering on `Mall_Customers.csv` (200 rows) with Elbow & Silhouette evaluation (`K=2..11`; `K=5` Silhouette `0.4166`, Inertia `168.25`), quantitative segment profiles (no invented demographic personas), CSV export, and interactive Streamlit dashboard (`app.py`).

## Screenshot / Visual Output
![Executed Pipeline Chart: Income vs. Spending Score Clusters](screenshots/clusters_income_vs_spending.png)

![clusters_age_vs_spending.png](screenshots/clusters_age_vs_spending.png)
![clusters_income_vs_spending.png](screenshots/clusters_income_vs_spending.png)
![elbow_and_silhouette.png](screenshots/elbow_and_silhouette.png)

## Installation
```bash
cd projects/11-mall-customer-segmentation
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
- 1/1 unit test + `main.py` pipeline pass via `numpy-kmeans-fallback` (`scikit-learn` & `streamlit` not pre-installed in offline sandbox).
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
