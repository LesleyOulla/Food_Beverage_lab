import streamlit as st
import pandas as pd
from snowflake.snowpark.context import get_active_session

def show_sales_dashboard():
    st.header("Sales Dashboard")

    session = get_active_session()

    query = """
    SELECT
        YEAR,
        MONTH,
        REGION,
        SUM(AMOUNT) AS TOTAL_SALES,
        COUNT(*) AS NB_TRANSACTIONS,
        AVG(AMOUNT) AS AVG_BASKET
    FROM ANYCOMPANY_LAB.SILVER.SALES_ENRICHED
    GROUP BY YEAR, MONTH, REGION
    ORDER BY YEAR, MONTH
    """

    df = session.sql(query).to_pandas()

    if df.empty:
        st.warning("Aucune donnée trouvée.")
        return

    # KPIs
    col1, col2, col3 = st.columns(3)

    col1.metric(" Ventes totales", f"{df['TOTAL_SALES'].sum():,.0f}")
    col2.metric(" Transactions", f"{df['NB_TRANSACTIONS'].sum():,.0f}")
    col3.metric(
        " Panier moyen",
        f"{df['TOTAL_SALES'].sum() / df['NB_TRANSACTIONS'].sum():,.2f}"
    )

    # Graph
    df["PERIOD"] = df["YEAR"].astype(str) + "-" + df["MONTH"].astype(str)

    st.subheader("Évolution des ventes")

    st.line_chart(df, x="PERIOD", y="TOTAL_SALES", color="REGION")

    st.subheader("Données")
    st.dataframe(df)