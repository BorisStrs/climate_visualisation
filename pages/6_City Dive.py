import streamlit as st

from utils.loader import load_regional_df, YEAR_COLS
from utils.charts import all_regions_trend_chart, city_trend_chart


st.title("Regional Trends")

df, _ = load_regional_df()

tab1, tab2 = st.tabs(["All regions", "Single region"])

# ==========================================================
# TAB 1 — ALL REGIONS
# ==========================================================
with tab1:

    col1, col2, col3 = st.columns([1, 3, 1])

    with col2:
        st.markdown(
            """
            <div style="
                background-color: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.08);
            ">
            """,
            unsafe_allow_html=True
        )

        fig = all_regions_trend_chart(df, YEAR_COLS)

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)


# ==========================================================
# TAB 2 — SINGLE REGION
# ==========================================================
with tab2:

    region = st.selectbox("Select region", df.index.tolist())

    col1, col2, col3 = st.columns([1, 3, 1])

    with col2:
        st.markdown(
            """
            <div style="
                background-color: white;
                padding: 25px;
                border-radius: 12px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.08);
            ">
            """,
            unsafe_allow_html=True
        )

        fig = city_trend_chart(df, region, YEAR_COLS)

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)