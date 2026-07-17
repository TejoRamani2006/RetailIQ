import streamlit as st
from utils.data_cleaning import load_data
import plotly.express as px

st.title("📈 Sales Analysis")

# Load dataset
df = load_data()

# Create Month column
df["Month"] = df["Date"].dt.to_period("M").astype(str)

monthly_sales = (
    df.groupby("Month")["TotalPrice"]
      .sum()
      .reset_index()
      .sort_values("Month")
)

st.subheader("Monthly Revenue Trend")

fig = px.line(
    monthly_sales,
    x="Month",
    y="TotalPrice",
    markers=True,
    title="Monthly Sales"
)

st.plotly_chart(fig, use_container_width=True)

st.subheader("Monthly Revenue Table")
st.dataframe(monthly_sales)