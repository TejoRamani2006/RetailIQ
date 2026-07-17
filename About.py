import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="RetailIQ Dashboard",
    page_icon="🛒",
    layout="wide"
)

st.title("🛒 RetailIQ Dashboard")
st.subheader("Smart Retail Sales Dashboard")

df = pd.read_excel("data/retail_data.xlsx")

st.success("Dataset Loaded Successfully!")

st.dataframe(df.head())