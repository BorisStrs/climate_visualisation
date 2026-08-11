import streamlit as st
from utils.loader import load_level1, build_mix_table
from utils.charts import heatmap, stacked_bars


st.title("UK Metro Region Climate Co-benefits Dashboard")

# Load data
by_la = load_level1()
mix   = build_mix_table(by_la)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs([" Heatmap", " Stacked Bars", " Raw Table"])

with tab1:
    st.subheader("Benefit Mix Heatmap")
    if mix.empty:
        st.warning("No data available — check CO_BENEFIT_COLS matches your data.")
    else:
        st.plotly_chart(heatmap(mix), use_container_width=True)

with tab2:
    st.subheader("Stacked Bar Chart")
    if mix.empty:
        st.warning("No data available — check CO_BENEFIT_COLS matches your data.")
    else:
        st.plotly_chart(stacked_bars(mix), use_container_width=True)

with tab3:
    st.subheader("Raw Data Table")
    st.dataframe(
        mix.round(2).style.background_gradient(cmap="RdYlGn", axis=None),
        use_container_width=True
    )