import streamlit as st
import pandas as pd

from utils.loader import YEAR_COLS, load_regional_df
from utils.charts import (
    plot_growth_bar,
    plot_region_trend,
    plot_region_annual_change,
)

st.title("Regional Growth Dashboard")

# =========================
# Load data
# =========================
regional_df, regional_change_df = load_regional_df()
ranked = regional_df.sort_values("growth_pct", ascending=False)


# =========================
# Helper: styled table
# =========================
def styled_table(df, gradient=None):
    return df.style \
        .format(precision=2) \
        .background_gradient(cmap=gradient, axis=1 if gradient else None) \
        .set_properties(**{
            "color": "black",
            "font-size": "12px"
        })


# =========================
# Tabs
# =========================
tab1, tab2 = st.tabs(["Overview", "Region Analysis"])


# ==========================================================
# TAB 1 — OVERVIEW
# ==========================================================
with tab1:

    # KPI ROW
    col1, col2, col3 = st.columns(3)

    with col1:
        with st.container(border=True):
            st.metric("Top Growth Region", ranked.index[0])

    with col2:
        with st.container(border=True):
            st.metric("Max Growth %", f"{ranked['growth_pct'].max():.0f}%")

    with col3:
        with st.container(border=True):
            st.metric("Average Growth %", f"{ranked['growth_pct'].mean():.0f}%")

    # CHART
    col1, col2, col3 = st.columns([1, 8, 1])

    with col2:
        with st.container(border=True):
            fig = plot_growth_bar(ranked)
            st.plotly_chart(fig, use_container_width=True)

    # RAW TABLE
    col1, col2, col3 = st.columns([1, 8, 1])

    with col2:
        with st.container(border=True):

            st.markdown("#### Growth Data")

            growth_table = ranked[["growth_abs", "growth_pct"]].copy()

            growth_table["growth_pct"] = growth_table["growth_pct"].map(lambda x: f"{x:.1f}%")

            st.dataframe(
                growth_table,
                use_container_width=True
            )


# ==========================================================
# TAB 2 — REGION ANALYSIS
# ==========================================================
with tab2:

    region = st.selectbox("Select region", regional_df.index.tolist())

    # CHARTS
    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown(f"### {region} — Co-benefit Trend (2025–2050)")
            fig1 = plot_region_trend(regional_df, region, YEAR_COLS)
            st.plotly_chart(fig1, use_container_width=True)

    with col2:
        with st.container(border=True):
            st.markdown(f"### {region} — Annual Change")
            fig2 = plot_region_annual_change(regional_change_df, region, YEAR_COLS)
            st.plotly_chart(fig2, use_container_width=True)

    # TIME SERIES TABLE
    col1, col2, col3 = st.columns([1, 8, 1])

    with col2:
        with st.container(border=True):

            st.markdown("#### Time-Series Data")

            region_data = regional_df.loc[region, YEAR_COLS].to_frame(name="Value").T

            st.dataframe(
                styled_table(region_data, gradient="Blues"),
                use_container_width=True
            )

    # CHANGE TABLE
    col1, col2, col3 = st.columns([1, 8, 1])

    with col2:
        with st.container(border=True):

            st.markdown("#### Year-on-Year Change")

            change_data = regional_change_df.loc[region, YEAR_COLS].to_frame(name="Change").T

            st.dataframe(
                styled_table(change_data, gradient="RdBu"),
                use_container_width=True
            )