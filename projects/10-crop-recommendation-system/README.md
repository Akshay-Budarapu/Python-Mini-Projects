# Crop Recommendation System (22-Class ML)

**Interface:** Streamlit ML Dashboard + CLI Pipeline  
**Author:** Akshay Budarapu

## Overview
Stratified 22-class classification pipeline on `Crop_recommendation.csv` (2,200 rows, 7 soil/climate features) with input validation (pH 0–14, humidity 0–100%), feature importances, confusion matrix, CLI inference, and Streamlit dashboard (`app.py`). Executed metrics: Accuracy `99.32%`, Macro F1 `0.9932`.

## Screenshot / Visual Output
![Executed Pipeline Chart: 22-Class Confusion Matrix](screenshots/confusion_matrix.png)

![confusion_matrix.png](screenshots/confusion_matrix.png)
![feature_correlation_heatmap.png](screenshots/feature_correlation_heatmap.png)
![feature_importances.png](screenshots/feature_importances.png)

## Installation
```bash
cd projects/10-crop-recommendation-system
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
- 2/2 unit tests + `main.py` pipeline pass via `numpy-cart-fallback` (`scikit-learn` & `streamlit` not pre-installed in offline sandbox). Educational model only.
- See root [`QUALITY_AND_TESTING_REPORT.md`](../../QUALITY_AND_TESTING_REPORT.md) and [`DEPLOYMENT.md`](../../DEPLOYMENT.md) for full environment details and hosting instructions.
