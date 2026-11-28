"""Airline Flight Delay Exploratory Data Analysis & Visualization.

Extracted and enhanced from `Panda.ipynb` (Cells 16-41) and `Panda (2).ipynb`.
Replaces the hardcoded Windows path (previously hardcoded local Downloads path)
with portable relative paths and expands basic inspection into delay-cause,
airport, and yearly trend analysis with saved charts.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

DELAY_CAUSE_COLS = {
    "Carrier": "Statistics.# of Delays.Carrier",
    "Late Aircraft": "Statistics.# of Delays.Late Aircraft",
    "National Aviation System": "Statistics.# of Delays.National Aviation System",
    "Weather": "Statistics.# of Delays.Weather",
    "Security": "Statistics.# of Delays.Security",
}


def load_airlines_data(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")
    df = pd.read_csv(csv_path)
    df = df.rename(columns={"Airport.Code": "Airport_Code"})
    return df


def compute_summary(df: pd.DataFrame) -> Dict[str, Any]:
    total_flights = int(df["Statistics.Flights.Total"].sum())
    delayed_flights = int(df["Statistics.Flights.Delayed"].sum())
    cancelled_flights = int(df["Statistics.Flights.Cancelled"].sum())
    on_time_flights = int(df["Statistics.Flights.On Time"].sum())

    cause_totals = {
        label: int(df[col].sum()) for label, col in DELAY_CAUSE_COLS.items()
    }
    top_airport_row = (
        df.groupby("Airport_Code")["Statistics.Flights.Delayed"].sum().sort_values(ascending=False)
    )

    return {
        "rows": int(len(df)),
        "columns": int(df.shape[1]),
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),
        "unique_airports": int(df["Airport_Code"].nunique()),
        "year_range": [int(df["Time.Year"].min()), int(df["Time.Year"].max())],
        "total_flights": total_flights,
        "delayed_flights": delayed_flights,
        "cancelled_flights": cancelled_flights,
        "on_time_rate_pct": round(100.0 * on_time_flights / total_flights, 2),
        "delay_rate_pct": round(100.0 * delayed_flights / total_flights, 2),
        "top_delayed_airport": str(top_airport_row.index[0]),
        "top_delayed_airport_count": int(top_airport_row.iloc[0]),
        "delay_causes_total": cause_totals,
    }


def generate_visualizations(df: pd.DataFrame, output_dir: Path) -> list[Path]:
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    saved: list[Path] = []

    # 1. Top 10 Airports by Total Delayed Flights
    airport_delays = (
        df.groupby("Airport_Code")["Statistics.Flights.Delayed"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
        / 1e3
    )
    fig, ax = plt.subplots(figsize=(9.5, 5))
    sns.barplot(x=airport_delays.index, y=airport_delays.values, hue=airport_delays.index, palette="Reds_r", legend=False, ax=ax)
    ax.set_title("Top 10 US Airports by Total Delayed Flights")
    ax.set_xlabel("Airport Code")
    ax.set_ylabel("Delayed Flights (Thousands)")
    plt.tight_layout()
    p1 = output_dir / "top10_delayed_airports.png"
    fig.savefig(p1, dpi=150)
    plt.close(fig)
    saved.append(p1)

    # 2. Breakdown of Delay Causes
    causes = pd.Series({k: df[v].sum() / 1e6 for k, v in DELAY_CAUSE_COLS.items()}).sort_values(
        ascending=True
    )
    fig, ax = plt.subplots(figsize=(9.5, 5))
    causes.plot(kind="barh", color="#2563eb", ax=ax)
    ax.set_title("Flight Delays by Primary Cause (2003-2016)")
    ax.set_xlabel("Number of Delays (Millions)")
    ax.set_ylabel("Delay Cause")
    plt.tight_layout()
    p2 = output_dir / "delay_causes_breakdown.png"
    fig.savefig(p2, dpi=150)
    plt.close(fig)
    saved.append(p2)

    # 3. Yearly Delay Rate Trend
    yearly = df.groupby("Time.Year")[
        ["Statistics.Flights.Delayed", "Statistics.Flights.Total"]
    ].sum()
    yearly["delay_rate_pct"] = 100.0 * yearly["Statistics.Flights.Delayed"] / yearly["Statistics.Flights.Total"]
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(yearly.index, yearly["delay_rate_pct"], marker="o", linewidth=2.2, color="#dc2626")
    ax.set_title("Annual Flight Delay Rate Across Major US Airports")
    ax.set_xlabel("Year")
    ax.set_ylabel("Delayed Flights (%)")
    ax.grid(True, alpha=0.35)
    plt.tight_layout()
    p3 = output_dir / "yearly_delay_rate_trend.png"
    fig.savefig(p3, dpi=150)
    plt.close(fig)
    saved.append(p3)

    return saved


def run_pipeline(csv_path: Path, output_dir: Path) -> Dict[str, Any]:
    df = load_airlines_data(csv_path)
    summary = compute_summary(df)
    charts = generate_visualizations(df, output_dir)
    summary["charts_generated"] = [c.name for c in charts]
    (output_dir / "airlines_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    return summary
