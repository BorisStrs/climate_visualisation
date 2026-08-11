import streamlit as st

from utils.loader import load_metro_totals, load_per_capita_totals
from utils.charts import metro_region_cobenefit_chart



st.markdown("### Total Co-benefits by Region")

df = load_per_capita_totals()

col1, col2, col3 = st.columns(3)

top_region = df.loc[df["Total (£m)"].idxmax(), "Region"]
top_value = df["Total (£m)"].max()

total_sum = df["Total (£m)"].sum()

with col1:
    with st.container(border=True):
        st.metric("Top Region (Total)", top_region)

with col2:
    with st.container(border=True):
        st.metric("Highest Total Value", f"£{top_value:,.0f}m")

with col3:
    with st.container(border=True):
        st.metric("Total Across Regions", f"£{total_sum:,.0f}m")


col1, col2, col3 = st.columns([1, 15, 1])

with col2:
    fig = metro_region_cobenefit_chart(df)
    st.plotly_chart(fig, use_container_width=False)

st.markdown("#### Regional Breakdown")

df_sorted = df.sort_values("Total (£m)", ascending=False)

st.dataframe(
    df_sorted[["Region", "Total (£m)", "£ per resident"]],
    use_container_width=True
)

st.markdown("""
**Insight:**  
Greater London generates the largest total co-benefits due to its scale, 
while smaller regions such as Liverpool City Region and Tyne & Wear 
demonstrate stronger performance on a per capita basis.
""")