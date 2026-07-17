import streamlit as st
from utils.data_cleaning import load_data

# Load dataset
df = load_data()

# Calculate Business Metrics
total_revenue = df["TotalPrice"].sum()
total_orders = df["OrderID"].nunique()
total_customers = df["CustomerID"].nunique()
total_products = df["Product"].nunique()

# Title
st.title("🏠 RetailIQ Decision Support System")

# Project Description
st.info("""
RetailIQ is an Intelligent Retail Decision Support System that analyzes retail sales data,
evaluates business performance, predicts sales trends, and provides AI-based recommendations
to support better business decisions.
""")

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
    "💰 Total Revenue",
    f"₹{total_revenue/100000:.2f} Lakhs"
)
with col2:
    st.metric("🛒 Total Orders", total_orders)

with col3:
    st.metric("👥 Customers", total_customers)

with col4:
    st.metric("📦 Products", total_products)

st.divider()
st.divider()

st.subheader("✨ Key Features")

col1, col2 = st.columns(2)

with col1:
    st.success("📊 Interactive Sales Dashboard")
    st.success("🧹 Automatic Data Preprocessing")
    st.success("📈 Sales Trend Analysis")
    st.success("🏆 Product Performance Analysis")

with col2:
    st.success("👥 Customer Insights")
    st.success("🤖 AI-Based Business Recommendations")
    st.success("🔮 Sales Prediction")
    st.success("📄 Download Business Report")
# Dataset Preview
st.subheader("📋 Dataset Preview")

st.dataframe(df.head(10), use_container_width=True)