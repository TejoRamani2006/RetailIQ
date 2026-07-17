import streamlit as st
import pandas as pd
from utils.data_cleaning import load_data
from sklearn.linear_model import LinearRegression
import numpy as np

# -----------------------------
# Load Data
# -----------------------------
df = load_data()

st.title("🧠 Intelligent Retail Decision Support System")

st.caption("RetailIQ analyzes retail sales data and automatically provides business insights and business recommendations.")

# -----------------------------
# Business Health Score
# -----------------------------
total_revenue = df["TotalPrice"].sum()
orders = df["OrderID"].nunique()
customers = df["CustomerID"].nunique()
products = df["Product"].nunique()

cancelled = len(df[df["OrderStatus"] == "Cancelled"])
completed = len(df[df["OrderStatus"] == "Completed"])

score = 0

# Revenue
if total_revenue > 1000000:
    score += 30
elif total_revenue > 700000:
    score += 20
else:
    score += 10

# Orders
if orders > 1000:
    score += 20
elif orders > 700:
    score += 15
else:
    score += 10

# Customers
if customers > 500:
    score += 20
else:
    score += 10

# Cancelled Orders
if cancelled < 100:
    score += 15
else:
    score += 5

# Product Variety
if products >= 5:
    score += 15
else:
    score += 10

st.header("🏆 Business Health Score")

st.metric("Overall Score", f"{score}/100")

if score >= 85:
    st.success("🟢 Excellent Business Performance")
elif score >= 70:
    st.warning("🟡 Good Business Performance")
else:
    st.error("🔴 Business Needs Improvement")

# -----------------------------
# Recommendations
# -----------------------------

st.divider()
st.header("🤖 AI Generated Business Recommendations")

top_product = df["Product"].value_counts().idxmax()

payment = df["PaymentMethod"].value_counts().idxmax()

st.success(
    f"'{top_product}' is the best-selling product. Increase inventory to avoid stock shortages."
)

st.info(
    f"Most customers prefer {payment}. Offer discounts or cashback on this payment method."
)

if completed > cancelled:
    st.success(
        "Most orders are completed successfully. Continue maintaining the current service quality."
    )
else:
    st.warning(
        "Order cancellations are relatively high. Review logistics and delivery operations."
    )

if total_revenue > 1000000:
    st.success(
        "Revenue is healthy. Expand product categories and retain loyal customers."
    )
else:
    st.warning(
        "Revenue can be improved through promotional campaigns."
    )

# -----------------------------
# Critical Business Alerts
# -----------------------------

st.divider()

st.header("🚨 Critical Business Alerts")

cancel_rate = (cancelled / orders) * 100

if cancel_rate > 15:
    st.error(
        f"High Order Cancellation Rate ({cancel_rate:.1f}%). Immediate action is recommended."
    )
else:
    st.success(
        f"Order Cancellation Rate is under control ({cancel_rate:.1f}%)."
    )

top_units = df["Product"].value_counts().max()

if top_units > 150:
    st.warning(
        f"'{top_product}' is in very high demand. Increase inventory."
    )

st.info(
    f"{payment} is the most preferred payment method. Consider exclusive offers."
)

# -----------------------------
# Machine Learning Sales Prediction
# -----------------------------

st.divider()

st.header("🤖 Machine Learning Sales Prediction")

# Monthly Revenue
monthly_sales = (
    df.groupby(df["Date"].dt.to_period("M"))["TotalPrice"]
    .sum()
    .reset_index()
)

monthly_sales["Month"] = range(1, len(monthly_sales) + 1)

# Features and Target
X = monthly_sales[["Month"]]
y = monthly_sales["TotalPrice"]

# Train Model
model = LinearRegression()
model.fit(X, y)

# Predict Next Month
next_month = np.array([[len(monthly_sales) + 1]])

predicted_sales = model.predict(next_month)[0]

# Trend
last_sales = y.iloc[-1]

if predicted_sales > last_sales:
    trend = "📈 Expected Growth"
elif predicted_sales < last_sales:
    trend = "📉 Expected Decline"
else:
    trend = "➡ Stable"

st.metric(
    "Predicted Next Month Revenue",
    f"₹{predicted_sales:,.2f}"
)

st.success(f"Prediction Trend : {trend}")

st.caption(
    "Prediction generated using a Linear Regression Machine Learning model trained on historical monthly sales."
)
from sklearn.metrics import r2_score

predictions = model.predict(X)


# -----------------------------
# Executive Summary
# -----------------------------

st.divider()

st.header("📊 Executive Summary")

st.write(f"**Total Revenue :** ₹{total_revenue:,.2f}")
st.write(f"**Total Orders :** {orders}")
st.write(f"**Total Customers :** {customers}")
st.write(f"**Best Selling Product :** {top_product}")
st.write(f"**Preferred Payment Method :** {payment}")
st.write(f"**Business Health Score :** {score}/100")

# -----------------------------
# Overall Business Decision
# -----------------------------

st.divider()

st.header("📋 Overall Business Decision")

if score >= 85:

    st.success("""
### 🟢 READY FOR EXPANSION

The business is performing exceptionally well.

Recommended Actions

• Increase inventory of best-selling products.

• Launch marketing campaigns.

• Introduce new product categories.

• Focus on customer retention.

• Continue monitoring monthly sales.
""")

elif score >= 70:

    st.warning("""
### 🟡 STABLE BUSINESS

The business is performing well.

Recommended Actions

• Improve marketing.

• Reduce cancelled orders.

• Increase repeat customers.

• Monitor sales every month.
""")

else:

    st.error("""
### 🔴 BUSINESS NEEDS IMPROVEMENT

Recommended Actions

• Improve customer satisfaction.

• Reduce order cancellations.

• Increase promotional offers.

• Improve delivery efficiency.
""")
    # -----------------------------
# Download Business Report
# -----------------------------

st.divider()

st.header("📄 Download Business Report")

report = f"""
RetailIQ - Business Performance Report

--------------------------------------------

Business Health Score : {score}/100

Total Revenue : ₹{total_revenue:,.2f}

Total Orders : {orders}

Total Customers : {customers}

Best Selling Product : {top_product}

Preferred Payment Method : {payment}

Order Cancellation Rate : {cancel_rate:.2f} %

Predicted Next Month Revenue : ₹{predicted_sales:,.2f}

Sales Trend : {trend}

--------------------------------------------

SMART RECOMMENDATIONS

• Increase stock of {top_product}.

• Provide offers on {payment} payments.

• Monitor cancelled orders regularly.

• Continue tracking monthly revenue.

--------------------------------------------

Overall Business Status

"""

if score >= 85:
    report += "Excellent Business Performance.\nBusiness is Ready for Expansion."

elif score >= 70:
    report += "Business is Stable.\nFocus on marketing and customer retention."

else:
    report += "Business Needs Improvement.\nReduce cancellations and improve customer satisfaction."

st.download_button(
    label="📥 Download Business Report",
    data=report,
    file_name="RetailIQ_Business_Report.txt",
    mime="text/plain"
)