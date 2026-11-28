"""NBA Player Data Cleaning, Aggregation, and Visualization.

Extracted and enhanced from `Panda.ipynb` (Cells 18-19, 29, 44-70).
Preserves the original workflow (missing-value inspection, mean salary
imputation, duplicate check, College/Age filtering, College grouping) while
fixing Pandas chained-assignment warnings and adding structured charts.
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


def load_nba_data(csv_path: Path) -> pd.DataFrame:
    if not csv_path.exists():
        raise FileNotFoundError(f"Dataset not found: {csv_path}")
    return pd.read_csv(csv_path)


def clean_nba_data(df: pd.DataFrame) -> tuple[pd.DataFrame, Dict[str, Any]]:
    """Audit and clean the NBA dataset without modifying the input frame."""
    raw_rows = len(df)
    raw_nulls = int(df.isnull().sum().sum())
    dup_count = int(df.duplicated(subset=["Name", "Age"]).sum())

    cleaned = df.dropna(how="all").copy()
    mean_salary = float(cleaned["Salary"].mean())
    cleaned["Salary"] = cleaned["Salary"].fillna(mean_salary)
    cleaned["College"] = cleaned["College"].fillna("Not Listed")
    cleaned = cleaned.drop_duplicates()

    summary = {
        "raw_rows": raw_rows,
        "cleaned_rows": len(cleaned),
        "raw_missing_cells": raw_nulls,
        "remaining_missing_cells": int(cleaned.isnull().sum().sum()),
        "duplicate_rows_detected": dup_count,
        "mean_salary_used_for_imputation": round(mean_salary, 2),
        "median_salary": round(float(cleaned["Salary"].median()), 2),
        "mean_age": round(float(cleaned["Age"].mean()), 2),
        "unique_teams": int(cleaned["Team"].nunique()),
        "players_over_30": int((cleaned["Age"] > 30).sum()),
        "texas_players_under_25": int(
            ((cleaned["College"] == "Texas") & (cleaned["Age"] < 25)).sum()
        ),
    }
    return cleaned, summary


def generate_visualizations(df: pd.DataFrame, output_dir: Path) -> list[Path]:
    """Create and save 3 analytical charts summarizing salaries, ages, and colleges."""
    output_dir.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")
    saved: list[Path] = []

    # 1. Top 10 teams by total payroll
    team_payroll = (
        df.groupby("Team")["Salary"].sum().sort_values(ascending=False).head(10) / 1e6
    )
    fig, ax = plt.subplots(figsize=(10, 5.5))
    sns.barplot(x=team_payroll.values, y=team_payroll.index, hue=team_payroll.index, palette="Blues_r", legend=False, ax=ax)
    ax.set_title("Top 10 NBA Teams by Total Payroll (Imputed Salaries)")
    ax.set_xlabel("Total Payroll (USD Millions)")
    ax.set_ylabel("Team")
    plt.tight_layout()
    p1 = output_dir / "top10_team_payroll.png"
    fig.savefig(p1, dpi=150)
    plt.close(fig)
    saved.append(p1)

    # 2. Salary distribution by position
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.boxplot(data=df, x="Position", y=df["Salary"] / 1e6, hue="Position", palette="Set2", legend=False, ax=ax)
    ax.set_title("NBA Player Salary Distribution by Position")
    ax.set_xlabel("Position")
    ax.set_ylabel("Salary (USD Millions)")
    plt.tight_layout()
    p2 = output_dir / "salary_by_position.png"
    fig.savefig(p2, dpi=150)
    plt.close(fig)
    saved.append(p2)

    # 3. Top 10 colleges represented (excluding Not Listed)
    colleges = df[df["College"] != "Not Listed"]["College"].value_counts().head(10)
    fig, ax = plt.subplots(figsize=(10, 5))
    sns.barplot(x=colleges.values, y=colleges.index, hue=colleges.index, palette="viridis", legend=False, ax=ax)
    ax.set_title("Top 10 Colleges by NBA Player Count")
    ax.set_xlabel("Number of Players")
    ax.set_ylabel("College")
    plt.tight_layout()
    p3 = output_dir / "top10_colleges.png"
    fig.savefig(p3, dpi=150)
    plt.close(fig)
    saved.append(p3)

    return saved


def run_pipeline(csv_path: Path, output_dir: Path) -> Dict[str, Any]:
    raw_df = load_nba_data(csv_path)
    cleaned_df, summary = clean_nba_data(raw_df)
    charts = generate_visualizations(cleaned_df, output_dir)
    summary["charts_generated"] = [c.name for c in charts]

    summary_path = output_dir / "nba_summary.json"
    summary_path.write_text(json.dumps(summary, indent=2), encoding="utf-8")
    return summary
