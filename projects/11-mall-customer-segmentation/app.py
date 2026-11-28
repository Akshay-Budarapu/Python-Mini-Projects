"""Streamlit Interactive Dashboard — Mall Customer Segmentation (K-Means)."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st

from src.model import run_segmentation

st.set_page_config(page_title="Mall Customer Segmentation", layout="wide")
BASE = Path(__file__).parent

st.title("Mall Customer Segmentation (K-Means Clustering)")
st.caption("Interactive K-Means clustering on `Mall_Customers.csv` (200 records). Segment summaries reflect numeric averages only—no invented demographic personas.")

with st.sidebar:
    st.header("Clustering Controls")
    k_val = st.slider("Number of Clusters (K)", min_value=2, max_value=10, value=5)

report = run_segmentation(BASE / "data" / "Mall_Customers.csv", BASE / "outputs", n_clusters=k_val)
segmented_df = pd.read_csv(BASE / "outputs" / "segmented_customers.csv")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Customers", f"{report['rows']}")
c2.metric("Selected K", f"{report['selected_k']}")
c3.metric("Silhouette Score", f"{report['silhouette_score']:.4f}")
c4.metric("Inertia", f"{report['inertia']:.2f}")

t1, t2, t3 = st.tabs(["Cluster Visualizations", "Segment Profiles", "Download Data"])

with t1:
    st.image(str(BASE / "outputs" / "elbow_and_silhouette.png"), use_container_width=True)
    col1, col2 = st.columns(2)
    col1.image(str(BASE / "outputs" / "clusters_income_vs_spending.png"), use_container_width=True)
    col2.image(str(BASE / "outputs" / "clusters_age_vs_spending.png"), use_container_width=True)

with t2:
    st.table(pd.DataFrame(report["cluster_profiles"]))

with t3:
    st.dataframe(segmented_df, use_container_width=True)
    st.download_button(
        "Download Segmented Customers CSV",
        data=segmented_df.to_csv(index=False).encode("utf-8"),
        file_name=f"mall_customers_k{k_val}.csv",
        mime="text/csv",
    )
