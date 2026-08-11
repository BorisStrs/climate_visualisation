import streamlit as st
from utils.loader import load_per_capita_totals, load_regional_df
from utils.charts import ranking_chart
from utils.analysis import build_ranking

st.title("Regional Ranking")

# --------------------------------
# Load data
# --------------------------------
df_totals = load_per_capita_totals()
df_growth, _ = load_regional_df()

df = df_totals.merge(
    df_growth[["growth_pct"]],
    left_on="Region",
    right_index=True
)

ranked_df = build_ranking(df)

# --------------------------------
# KPIs (clean boxes)
# --------------------------------
col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.metric("Top Region", ranked_df.index[0])

with col2:
    with st.container(border=True):
        st.metric("Top Score", f"{ranked_df['score'].max():.2f}")

with col3:
    with st.container(border=True):
        st.metric("Average Score", f"{ranked_df['score'].mean():.2f}")

# --------------------------------
# Chart (centered white card)
# --------------------------------
col1, col2, col3 = st.columns([1, 6, 1])

with col2:
    with st.container(border=True):
        st.plotly_chart(
            ranking_chart(ranked_df),
            use_container_width=False
        )
top = ranked_df.iloc[0]
bottom = ranked_df.iloc[-1]

st.markdown("### Insight")

st.markdown(f"""
**{ranked_df.index[0]} ranks highest**, driven by a strong balance of total value, efficiency, and growth.  
In contrast, **{ranked_df.index[-1]} shows the lowest performance**, indicating weaker outcomes across key indicators.

This suggests that **investment strategies should prioritise high-performing regions for immediate impact**, 
while lower-ranked regions may require targeted policy intervention to improve performance.
""")
# --------------------------------
# Styled table (very important)
# --------------------------------
st.markdown("### Detailed Ranking")

styled = ranked_df.style \
    .format({
        "score": "{:.2f}",
        "growth_pct": "{:.0f}%",
        "£ per resident": "£{:.0f}",
        "Total (£m)": "£{:.0f}m"
    }) \
    .background_gradient(subset=["score"], cmap="Blues") \
    .set_properties(**{
        "color": "black",
        "background-color": "white"
    })

col1, col2, col3 = st.columns([1, 6, 1])

with col2:
    with st.container(border=True):
        st.dataframe(styled, use_container_width=True)