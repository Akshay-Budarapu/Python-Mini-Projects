"""Streamlit Interactive Dashboard — NBA Player Data Analysis."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

from src.analysis import clean_nba_data, load_nba_data

st.set_page_config(page_title="NBA Player Data Analysis", layout="wide")
DATA_PATH = Path(__file__).parent / "data" / "nba.csv"


@st.cache_data
def get_data():
    raw = load_nba_data(DATA_PATH)
    return clean_nba_data(raw)


cleaned_df, summary = get_data()

st.title("NBA Player Roster & Salary Analytics")
st.caption("Historical dataset exploration (`nba.csv`, 457 cleaned player records). Values reflect the archived dataset rather than current NBA rosters.")

with st.sidebar:
    st.header("Filters")
    teams = sorted(cleaned_df["Team"].unique().tolist())
    positions = sorted(cleaned_df["Position"].unique().tolist())
    selected_teams = st.multiselect("Teams", teams, default=teams[:6])
    selected_pos = st.multiselect("Positions", positions, default=positions)
    age_range = st.slider("Age Range", int(cleaned_df["Age"].min()), int(cleaned_df["Age"].max()), (19, 40))

filtered = cleaned_df[
    cleaned_df["Team"].isin(selected_teams or teams)
    & cleaned_df["Position"].isin(selected_pos or positions)
    & cleaned_df["Age"].between(age_range[0], age_range[1])
]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Filtered Players", f"{len(filtered)}")
c2.metric("Mean Salary", f"${filtered['Salary'].mean():,.0f}" if len(filtered) else "$0")
c3.metric("Median Age", f"{filtered['Age'].median():.1f}" if len(filtered) else "0")
c4.metric("Teams Shown", f"{filtered['Team'].nunique()}")

tab1, tab2, tab3 = st.tabs(["Player Explorer & Comparison", "Team & Position Salary", "Download Report"])

with tab1:
    search = st.text_input("Search player by name or college")
    view = filtered[
        filtered["Name"].str.contains(search, case=False, na=False)
        | filtered["College"].str.contains(search, case=False, na=False)
    ] if search else filtered
    st.dataframe(view.sort_values("Salary", ascending=False), use_container_width=True, height=340)

    st.subheader("Head-to-Head Player Comparison")
    names = sorted(cleaned_df["Name"].tolist())
    p1, p2 = st.columns(2)
    left = p1.selectbox("Player A", names, index=0)
    right = p2.selectbox("Player B", names, index=min(1, len(names) - 1))
    st.table(cleaned_df[cleaned_df["Name"].isin([left, right])][["Name", "Team", "Position", "Age", "Height", "Weight", "College", "Salary"]])

with tab2:
    fig, ax = plt.subplots(figsize=(9, 4.5))
    sns.boxplot(data=filtered, x="Position", y=filtered["Salary"] / 1e6, hue="Position", palette="Set2", legend=False, ax=ax)
    ax.set_ylabel("Salary (USD Millions)")
    ax.set_title("Salary Distribution by Position")
    st.pyplot(fig)

with tab3:
    st.download_button(
        "Download Filtered NBA CSV",
        data=filtered.to_csv(index=False).encode("utf-8"),
        file_name="nba_filtered_report.csv",
        mime="text/csv",
    )
