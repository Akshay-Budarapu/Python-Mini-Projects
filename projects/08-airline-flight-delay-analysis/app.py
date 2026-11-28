"""Streamlit Interactive Dashboard — US Airline Flight Delay Insights (2003-2016)."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

from src.analysis import DELAY_CAUSE_COLS, compute_summary, load_airlines_data

st.set_page_config(page_title="Airline Flight Delay Analysis", layout="wide")
DATA_PATH = Path(__file__).parent / "data" / "airlines.csv"


@st.cache_data
def get_data():
    return load_airlines_data(DATA_PATH)


df = get_data()

st.title("US Airline Flight Delay Insights (2003–2016)")
st.caption("Descriptive exploratory analysis of 4,408 airport-month records across 29 major US airports. Associations shown are descriptive, not causal.")

with st.sidebar:
    st.header("Filters")
    airports = sorted(df["Airport_Code"].unique().tolist())
    sel_airports = st.multiselect("Airports", airports, default=airports[:8])
    yr_min, yr_max = int(df["Time.Year"].min()), int(df["Time.Year"].max())
    yr_range = st.slider("Year Range", yr_min, yr_max, (yr_min, yr_max))

sub = df[df["Airport_Code"].isin(sel_airports or airports) & df["Time.Year"].between(yr_range[0], yr_range[1])]
stats = compute_summary(sub) if len(sub) else {}

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Flights", f"{stats.get('total_flights', 0):,}")
c2.metric("On-Time Rate", f"{stats.get('on_time_rate_pct', 0):.2f}%")
c3.metric("Delay Rate", f"{stats.get('delay_rate_pct', 0):.2f}%")
c4.metric("Top Delayed Airport", str(stats.get("top_delayed_airport", "—")))

tab1, tab2, tab3 = st.tabs(["Delay Causes & Airports", "Seasonal & Yearly Trends", "Export"])

with tab1:
    causes = pd.Series({k: sub[v].sum() for k, v in DELAY_CAUSE_COLS.items()}).sort_values()
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    causes.plot(kind="barh", color="#2563eb", ax=ax)
    ax.set_title("Total Delays by Reported Cause")
    ax.set_xlabel("Delayed Flights")
    st.pyplot(fig)

with tab2:
    monthly = sub.groupby("Time.Month")[["Statistics.Flights.Delayed", "Statistics.Flights.Total"]].sum()
    monthly["delay_rate_pct"] = 100.0 * monthly["Statistics.Flights.Delayed"] / monthly["Statistics.Flights.Total"]
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.plot(monthly.index, monthly["delay_rate_pct"], marker="o", color="#dc2626", linewidth=2)
    ax.set_title("Seasonal Delay Rate by Calendar Month (1–12)")
    ax.set_xlabel("Month")
    ax.set_ylabel("Delay Rate (%)")
    ax.set_xticks(range(1, 13))
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)

with tab3:
    st.download_button(
        "Download Filtered Airlines CSV",
        data=sub.to_csv(index=False).encode("utf-8"),
        file_name="airlines_filtered.csv",
        mime="text/csv",
    )
