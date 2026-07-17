import streamlit as st
import plotly.express as px
from utils.data_cleaning import load_data

# -----------------------------
# Load Cleaned Dataset
# -----------------------------
df = load_data()

# -----------------------------
# Page Title
# -----------------------------
st.title("📊 Exploratory Data Analysis (EDA)")

st.info("""
This page summarizes the dataset after preprocessing.
It provides insights about missing values, duplicate records,
dataset dimensions and data quality before visualization.
""")

# -----------------------------
# Dataset Metrics
# -----------------------------
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("📄 Total Records", df.shape[0])

with col2:
    st.metric("📑 Total Columns", df.shape[1])

with col3:
    st.metric("⚠ Missing Values", int(df.isnull().sum().sum()))

st.divider()

# -----------------------------
# Dataset Information
# -----------------------------
st.subheader("📋 Dataset Information")

info_df = df.dtypes.reset_index()
info_df.columns = ["Column", "Data Type"]

st.dataframe(info_df, use_container_width=True)

st.divider()

# -----------------------------
# Dataset Preview
# -----------------------------
st.subheader("👀 Dataset Preview")

st.dataframe(df.head(), use_container_width=True)

st.divider()

# -----------------------------
# Missing Values
# -----------------------------
st.subheader("❌ Missing Values")

missing = df.isnull().sum().reset_index()
missing.columns = ["Column", "Missing Values"]

fig1 = px.bar(
    missing,
    x="Column",
    y="Missing Values",
    color="Missing Values",
    title="Missing Values in Dataset"
)

st.plotly_chart(fig1, use_container_width=True)

st.divider()

# -----------------------------
# Product Frequency
# -----------------------------
st.subheader("🏆 Top Selling Products")

top_products = df["Product"].value_counts().reset_index()
top_products.columns = ["Product", "Orders"]

fig2 = px.bar(
    top_products,
    x="Product",
    y="Orders",
    color="Product",
    title="Product Frequency"
)

st.plotly_chart(fig2, use_container_width=True)

st.divider()

# -----------------------------
# Quantity Distribution
# -----------------------------
st.subheader("📦 Quantity Distribution")

fig3 = px.histogram(
    df,
    x="Quantity",
    nbins=10,
    title="Distribution of Quantity Sold"
)

st.plotly_chart(fig3, use_container_width=True)

st.divider()

# -----------------------------
# Sales Distribution
# -----------------------------
st.subheader("💰 Sales Distribution")

fig4 = px.box(
    df,
    y="TotalPrice",
    title="Total Price Distribution"
)

st.plotly_chart(fig4, use_container_width=True)

st.divider()

# -----------------------------
# Statistical Summary
# -----------------------------
st.subheader("📈 Statistical Summary")

st.dataframe(df.describe(), use_container_width=True)

st.divider()

# -----------------------------
# Data Quality Status
# -----------------------------
st.success("""
✅ **Data preprocessing completed successfully**

The dataset has been cleaned by:
- Removing duplicate records
- Handling missing values
- Converting date and numeric columns
- Removing invalid negative values
- Standardizing text fields

The dataset is now ready for visualization, analytics, and intelligent business recommendations.
""")