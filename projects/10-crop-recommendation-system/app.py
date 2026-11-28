"""Streamlit ML Dashboard — Crop Recommendation System."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.model import CropRecommender

st.set_page_config(page_title="Crop Recommendation System", layout="wide")
BASE = Path(__file__).parent


@st.cache_resource
def load_model():
    rec = CropRecommender(random_state=42, test_size=0.2)
    report = rec.train_and_evaluate(BASE / "data" / "Crop_recommendation.csv", BASE / "outputs")
    return rec, report


rec, report = load_model()

st.title("Crop Recommendation System (22-Class Classification)")
st.caption(f"Backend: `{report['backend']}` · 2,200 labeled soil & climate records · Educational ML model (not a substitute for local agronomy advice).")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Test Accuracy", f"{report['metrics']['accuracy']*100:.2f}%")
c2.metric("Macro F1", f"{report['metrics']['macro_f1']:.4f}")
c3.metric("Crop Classes", f"{report['num_classes']}")
c4.metric("Test Samples", f"{report['test_samples']}")

t1, t2, t3 = st.tabs(["Recommend Crop", "Evaluation & Confusion Matrix", "Dataset & Report"])

with t1:
    col1, col2 = st.columns(2)
    n_val = col1.number_input("Nitrogen (N)", 0.0, 200.0, 90.0)
    p_val = col1.number_input("Phosphorus (P)", 0.0, 200.0, 42.0)
    k_val = col1.number_input("Potassium (K)", 0.0, 250.0, 43.0)
    ph_val = col1.slider("Soil pH", 0.0, 14.0, 6.5, 0.1)
    temp = col2.number_input("Temperature (°C)", 0.0, 55.0, 21.0)
    hum = col2.slider("Relative Humidity (%)", 0.0, 100.0, 82.0)
    rain = col2.number_input("Rainfall (mm)", 0.0, 400.0, 203.0)
    if st.button("Recommend Best Crop"):
        crop = rec.recommend(n_val, p_val, k_val, temp, hum, ph_val, rain)
        st.success(f"Recommended Crop: **{crop}**")

with t2:
    st.image(str(BASE / "outputs" / "feature_importances.png"), use_container_width=True)
    st.image(str(BASE / "outputs" / "confusion_matrix.png"), use_container_width=True)

with t3:
    df = pd.read_csv(BASE / "data" / "Crop_recommendation.csv")
    st.dataframe(df.head(50), use_container_width=True)
    st.download_button("Download Metrics JSON", data=json.dumps(report, indent=2), file_name="crop_metrics.json")
