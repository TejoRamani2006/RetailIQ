import streamlit as st
from utils.data_cleaning import load_data

st.title("📄 Reports")

# Load Dataset
df = load_data()

st.subheader("Complete Retail Dataset")
st.dataframe(df)

st.markdown("---")

st.subheader("Dataset Summary")

col1, col2 = st.columns(2)

col1.metric("Total Records", len(df))
col2.metric("Total Revenue", f"₹{df['TotalPrice'].sum():,.2f}")

st.write("### Statistical Summary")
st.dataframe(df.describe())

st.markdown("---")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="📥 Download Report (CSV)",
    data=csv,
    file_name="RetailIQ_Report.csv",
    mime="text/csv"
)