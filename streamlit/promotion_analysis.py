import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

def show_promotion_analysis():
    st.header(" Promotion Analysis")

    st.warning("""
     Les données de promotions ne peuvent pas être analysées correctement.

    - Ventes : 2012–2019
    - Promotions : 2020–2025

    ➜ Aucun recouvrement temporel
    ➜ Impossible de mesurer l’impact réel
    """)

    session = get_active_session()

    query = """
    SELECT
        PRODUCT_CATEGORY,
        REGION,
        PROMOTION_TYPE,
        DISCOUNT_PERCENTAGE
    FROM ANYCOMPANY_LAB.SILVER.PROMOTIONS_CLEAN
    """

    df = session.sql(query).to_pandas()

    if df.empty:
        st.warning("Aucune donnée promo.")
        return

    st.subheader("Promotions par région")

    promo_region = df.groupby("REGION").size().reset_index(name="NB_PROMOS")

    st.bar_chart(promo_region, x="REGION", y="NB_PROMOS")

    st.subheader("Données")
    st.dataframe(df)