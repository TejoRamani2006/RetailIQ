import streamlit as st
from utils.data_cleaning import load_data
import plotly.express as px

st.title("👥 Customer Insights")

df = load_data()

# Payment Method
payment = df["PaymentMethod"].value_counts().reset_index()
payment.columns = ["Payment Method", "Orders"]

st.subheader("💳 Payment Method Distribution")

fig1 = px.pie(
    payment,
    names="Payment Method",
    values="Orders",
    hole=0.4
)

st.plotly_chart(fig1, use_container_width=True)

# Order Status
status = df["OrderStatus"].value_counts().reset_index()
status.columns = ["Order Status", "Count"]

st.subheader("📦 Order Status Distribution")

fig2 = px.bar(
    status,
    x="Order Status",
    y="Count",
    color="Order Status",
    text_auto=True
)

st.plotly_chart(fig2, use_container_width=True)

# Referral Source
referral = df["ReferralSource"].value_counts().reset_index()
referral.columns = ["Referral Source", "Customers"]

st.subheader("🌐 Referral Sources")

fig3 = px.bar(
    referral,
    x="Referral Source",
    y="Customers",
    color="Referral Source",
    text_auto=True
)

st.plotly_chart(fig3, use_container_width=True)