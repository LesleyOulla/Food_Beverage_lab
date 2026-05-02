import streamlit as st

from sales_dashboard import show_sales_dashboard
from promotion_analysis import show_promotion_analysis
from marketing_roi import show_marketing_roi

st.set_page_config(
    page_title="AnyCompany Marketing Analytics",
    page_icon="",
    layout="wide"
)

st.title(" AnyCompany Food & Beverage – Marketing Analytics")

tab1, tab2, tab3 = st.tabs([
    " Sales Dashboard",
    " Promotion Analysis",
    " Marketing ROI"
])

with tab1:
    show_sales_dashboard()

with tab2:
    show_promotion_analysis()

with tab3:
    show_marketing_roi()