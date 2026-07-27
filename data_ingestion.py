import pandas as pd

files = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]

for file in files:
    df = pd.read_csv("data/raw/" + file)

    print("\n" + "=" * 50)
    print("File Name:", file)
    print("=" * 50)

    print("Shape:")
    print(df.shape)

    print("\nData Types:")
    print(df.dtypes)

    print("\nFirst 5 Rows:")
    print(df.head())

df = pd.read_csv("data/raw/01_fund_master.csv")

print("Unique Fund Houses:")
print(df["fund_house"].unique())

print("\nUnique Categories:")
print(df["category"].unique())

print("\nUnique Sub-Categories:")
print(df["sub_category"].unique())

print("\nUnique Risk Categories:")
print(df["risk_category"].unique())


# Load the datasets
fund_master = pd.read_csv("data/raw/01_fund_master.csv")
nav_history = pd.read_csv("data/raw/02_nav_history.csv")

# Get unique AMFI scheme codes
fund_codes = set(fund_master["amfi_code"].astype(str))
nav_codes = set(nav_history["amfi_code"].astype(str))

# Find missing codes
missing_codes = fund_codes - nav_codes

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))

if len(missing_codes) == 0:
    print("\n✅ All AMFI codes in fund_master exist in nav_history.")
else:
    print("\n❌ Missing AMFI Codes:")
    print(missing_codes)

# Data Quality Summary
print("\n----- Data Quality Summary -----")
print(f"Total Fund Master Codes: {len(fund_codes)}")
print(f"Total NAV History Codes: {len(nav_codes)}")
print(f"Missing Codes: {len(missing_codes)}")