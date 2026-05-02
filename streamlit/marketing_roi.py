import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

def show_marketing_roi():
    st.header(" Marketing ROI")

    session = get_active_session()

    query = """
    SELECT
        CAMPAIGN_NAME,
        REGION,
        BUDGET,
        REACH,
        CONVERSION_RATE,
        (REACH * CONVERSION_RATE) AS CONVERSIONS,
        BUDGET / NULLIF(REACH * CONVERSION_RATE, 0) AS COST_PER_CONVERSION
    FROM ANYCOMPANY_LAB.SILVER.MARKETING_CAMPAIGNS_CLEAN
    ORDER BY COST_PER_CONVERSION
    """

    df = session.sql(query).to_pandas()

    if df.empty:
        st.warning("Aucune campagne trouvée.")
        return

    # KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric(" Budget total", f"{df['BUDGET'].sum():,.0f}")
    col2.metric(" Reach total", f"{df['REACH'].sum():,.0f}")
    col3.metric(" Coût moyen / conversion", f"{df['COST_PER_CONVERSION'].mean():,.2f}")

    st.subheader("Top campagnes")

    st.bar_chart(df.head(10), x="CAMPAIGN_NAME", y="CONVERSIONS")

    st.subheader("Données")
    st.dataframe(df)