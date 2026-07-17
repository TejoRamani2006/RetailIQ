import pandas as pd

def load_data():

    # Load Dataset
    df = pd.read_excel("data/retail_data.xlsx")

    # -----------------------------
    # Data Preprocessing
    # -----------------------------

    # Remove duplicate rows
    df.drop_duplicates(inplace=True)

    # Handle missing values
    df["CouponCode"] = df["CouponCode"].fillna("No Coupon")

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"])

    # Convert numeric columns
    df["Quantity"] = pd.to_numeric(df["Quantity"])
    df["UnitPrice"] = pd.to_numeric(df["UnitPrice"])
    df["TotalPrice"] = pd.to_numeric(df["TotalPrice"])

    # Remove negative values (if any)
    df = df[
        (df["Quantity"] >= 0) &
        (df["UnitPrice"] >= 0) &
        (df["TotalPrice"] >= 0)
    ]

    # Remove leading/trailing spaces
    df["Product"] = df["Product"].str.strip()
    df["PaymentMethod"] = df["PaymentMethod"].str.strip()
    df["OrderStatus"] = df["OrderStatus"].str.strip()
    df["ReferralSource"] = df["ReferralSource"].str.strip()

    return df