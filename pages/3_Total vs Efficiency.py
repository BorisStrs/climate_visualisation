import streamlit as st

from utils.loader import load_per_capita_totals
from utils.charts import quadrant_chart


st.title("Scale vs Efficiency Analysis")

st.write(
    "This chart compares total climate co-benefits (scale) "
    "against per-resident value (efficiency)."
)

df = load_per_capita_totals()

tab1, tab2 = st.tabs(["Chart", "Data"])

# =========================================
# CHART TAB
# =========================================
with tab1:

    # Centered layout
    col1, col2, col3 = st.columns([1, 3, 1])

    with col2:
    
        fig = quadrant_chart(df)

        st.plotly_chart(fig, use_container_width=True)

        st.markdown("</div>", unsafe_allow_html=True)

# =========================================
# DATA TAB
# =========================================
with tab2:
    st.dataframe(df, use_container_width=True)