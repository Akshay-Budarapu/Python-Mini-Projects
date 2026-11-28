"""Streamlit ML Dashboard — Solar Power Generation Prediction."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.model import SolarPowerPredictor, TARGET_COL

st.set_page_config(page_title="Solar Power Prediction", layout="wide")
BASE = Path(__file__).parent


@st.cache_resource
def load_trained():
    predictor = SolarPowerPredictor(random_state=42, test_size=0.2)
    report, df = predictor.train_and_evaluate(BASE / "data" / "solarpowergeneration.csv", BASE / "outputs")
    return predictor, report, df


predictor, report, df = load_trained()

st.title("Solar Power Generation Prediction (Regression)")
st.caption(f"Backend: `{report['backend']}` · 4,213 records · 20 weather/solar-angle features · Leakage-free 80/20 split.")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Test R²", f"{report['test_metrics']['r2']:.4f}")
c2.metric("Test MAE", f"{report['test_metrics']['mae']:.2f} kW")
c3.metric("Test RMSE", f"{report['test_metrics']['rmse']:.2f} kW")
c4.metric("Train R²", f"{report['train_metrics']['r2']:.4f}")

t1, t2, t3 = st.tabs(["Interactive Prediction", "Model Comparison & Diagnostics", "Dataset & Report"])

with t1:
    st.subheader("Estimate Generated Solar Power (kW)")
    defaults = df.drop(columns=[TARGET_COL]).median().to_dict()
    inputs = {}
    cols = st.columns(4)
    for idx, feat in enumerate(predictor.feature_names):
        inputs[feat] = cols[idx % 4].number_input(feat, value=float(round(defaults[feat], 2)))
    if st.button("Predict Solar Output"):
        pred_kw = predictor.predict(inputs)
        st.success(f"Estimated Solar Output: **{pred_kw:,.2f} kW** (Linear Regression estimate; not for live grid dispatch).")

with t2:
    comp_rows = [
        {"Model": k, "Train R²": v["train"]["r2"], "Test R²": v["test"]["r2"], "Test MAE": v["test"]["mae"], "Test RMSE": v["test"]["rmse"]}
        for k, v in report["model_comparison"].items()
    ]
    st.table(pd.DataFrame(comp_rows))
    st.image(str(BASE / "outputs" / "actual_vs_predicted_and_residuals.png"), use_container_width=True)
    st.image(str(BASE / "outputs" / "top_feature_coefficients.png"), use_container_width=True)

with t3:
    st.dataframe(df.head(50), use_container_width=True)
    st.download_button("Download Metrics JSON", data=json.dumps(report, indent=2), file_name="solar_metrics.json")
