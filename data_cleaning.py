import pandas as pd
import numpy as np

# Load NAV History dataset
df = pd.read_csv("data/raw/02_nav_history.csv")

# Display first 5 rows
print(df.head())

# Convert date column to datetime
df["date"] = pd.to_datetime(df["date"])

# Sort by AMFI code and date
df = df.sort_values(by=["amfi_code", "date"])

# Forward-fill missing NAV values
df["nav"] = df.groupby("amfi_code")["nav"].ffill()

# Remove duplicate rows
df = df.drop_duplicates()

# Keep only valid NAV values (NAV > 0)
df = df[df["nav"] > 0]

# Save cleaned file
df.to_csv("data/processed/02_nav_history_cleaned.csv", index=False)

print("02_nav_history.csv cleaned successfully!")

df = pd.read_csv("data/raw/08_investor_transactions.csv")
# Read investor transactions
df = pd.read_csv("data/raw/08_investor_transactions.csv")

# Standardize transaction_type
df["transaction_type"] = df["transaction_type"].str.strip().str.title()

# Keep only valid amounts
df = df[df["amount_inr"] > 0]

# Convert date
df["transaction_date"] = pd.to_datetime(df["transaction_date"])

# Standardize KYC status
df["kyc_status"] = df["kyc_status"].str.strip().str.title()

# Save cleaned file
df.to_csv("data/processed/08_investor_transactions_cleaned.csv", index=False)

print("08_investor_transactions.csv cleaned successfully!")

# Clean 07_scheme_performance.csv

df = pd.read_csv("data/raw/07_scheme_performance.csv")

# Show column names
print("Columns in CSV:")
print(df.columns)

# Remove duplicate rows
df = df.drop_duplicates()

# Convert all possible numeric columns to numbers
for col in df.columns:
    if "return" in col.lower() or "expense" in col.lower():
        df[col] = pd.to_numeric(df[col], errors="coerce")

# Validate expense ratio range (0.1% - 2.5%)
df = df[
    (df["expense_ratio_pct"] >= 0.1) &
    (df["expense_ratio_pct"] <= 2.5)
]

# Save cleaned file
df.to_csv("data/processed/07_scheme_performance_cleaned.csv", index=False)

print("07_scheme_performance.csv cleaned successfully!")