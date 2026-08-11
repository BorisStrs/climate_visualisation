import streamlit as st
from utils.loader import load_per_capita_totals
from utils.charts import per_capita_chart

st.title("Per Capita Co-benefits")


# Load data
df = load_per_capita_totals()

tab1, tab2 = st.tabs(["Chart", "Data"])

with tab1:

    # Centered layout
    col1, col2, col3 = st.columns([1, 20, 1])

    with col2:

        # White card container
    

        fig = per_capita_chart(df)
        st.plotly_chart(fig, use_container_width=False)



        st.markdown("### Key Metrics")

        col1, col2, col3 = st.columns(3)

        with col1:
            with st.container(border=True):
                st.metric("Top Region", "Liverpool CR")

        with col2:
            with st.container(border=True):
                st.metric("Highest £ / Resident", "£2,316")

        with col3:
            with st.container(border=True):
                st.metric("Total Co-benefits", "£XX bn")

        df["Rank"] = df["£ per resident"].rank(ascending=False)
        st.markdown("""
        **Key Insight:**  
        Liverpool City Region delivers the highest co-benefits per resident, 
        while Greater London generates the largest total value but lower efficiency.
        """)

        st.dataframe(
            df.sort_values("Rank"),
            use_container_width=True
        )

# Show table (optional)



with tab2:
    st.dataframe(df, use_container_width=True)
# Chart
