import streamlit as st
from utils.loader import load_level3, REGIONS
from utils.charts import (
    pathway_100_stacked_bar,
    pathway_bar,
    damage_type_bar,
    pathway_treemap,
    LABEL_MAP
)

st.title("Drivers & Mechanisms")
st.markdown("### Drivers of Co-benefits")

df = load_level3()

# --------------------------------
# FILTER ONLY YOUR TARGET REGIONS
# --------------------------------
valid_regions = list(REGIONS.keys())
df = df[df["region"].isin(valid_regions)]

regions = sorted(df["region"].unique())
region = st.selectbox("Select region", regions)

d = df[df["region"] == region]

# --------------------------------
# KPI SECTION
# --------------------------------
total_value = d["total"].sum()

top_pathway = (
    d.groupby("damage_pathway")["total"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

top_type = (
    d.groupby("damage_type")["total"]
    .sum()
    .sort_values(ascending=False)
    .index[0]
)

top_pathway_label = LABEL_MAP.get(top_pathway, top_pathway)

col1, col2, col3 = st.columns(3)

with col1:
    with st.container(border=True):
        st.metric("Total Value (£m)", f"{total_value:,.0f}")

with col2:
    with st.container(border=True):
        st.metric("Top Driver", top_pathway_label)

with col3:
    with st.container(border=True):
        st.metric("Main Impact Type", top_type)

# --------------------------------
# TABS
# --------------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "Summary",
    "Breakdown",
    "Stacked Bar",
    "Raw Data"
])

# --------------------------------
# TAB 1 — SUMMARY
# --------------------------------
with tab1:

    col1, col2, col3 = st.columns([1, 6, 1])

    with col2:
        with st.container(border=True):

            st.markdown("#### Main Drivers")

            fig1 = pathway_bar(df, region)
            fig1.update_layout(height=350)

            st.plotly_chart(fig1, use_container_width=True)

            st.markdown("#### Impact Types")

            fig2 = damage_type_bar(df, region)
            fig2.update_layout(height=350)

            st.plotly_chart(fig2, use_container_width=True)

# --------------------------------
# TAB 2 — TREEMAP
# --------------------------------
with tab2:

    col1, col2, col3 = st.columns([1, 6, 1])

    with col2:
        with st.container(border=True):

            st.markdown("#### Pathway Breakdown")

            fig3 = pathway_treemap(df, region)
            fig3.update_layout(height=500)

            st.plotly_chart(fig3, use_container_width=True)

# --------------------------------
# TAB 3 — STACKED BAR (BIG)
# --------------------------------
with tab3:

    col1, col2, col3 = st.columns([1, 8, 1])

    with col2:
        with st.container(border=True):

            st.markdown("#### Composition of Co-benefits (%)")

            fig4 = pathway_100_stacked_bar(df, region)

            fig4.update_layout(
                height=600,   # 🔥 taller
                margin=dict(l=40, r=40, t=40, b=40)
            )

            st.plotly_chart(fig4, use_container_width=True)

# --------------------------------
# TAB 4 — RAW DATA
# --------------------------------
with tab4:

    st.markdown("#### Underlying Data")

    raw_table = (
        d.groupby(["co-benefit_type", "damage_pathway", "damage_type"])["total"]
        .sum()
        .reset_index()
    )

    st.dataframe(
        raw_table.round(2),
        use_container_width=True
    )

# --------------------------------
# INSIGHT TEXT
# --------------------------------
st.markdown("### Key insight")

st.markdown(
    f"""
    **{region}’s benefits are primarily driven by _{top_pathway_label}_**,  
    with impacts largely concentrated in **{top_type} outcomes**.

    This suggests investment should prioritise policies targeting this pathway.
    """
)