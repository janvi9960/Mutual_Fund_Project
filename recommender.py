import pandas as pd

# Load fund performance data
df = pd.read_csv("data/processed/07_scheme_performance_cleaned.csv")

# Risk appetite mapping
risk_map = {
    "Low": ["Low"],
    "Moderate": ["Moderate", "Moderately High"],
    "High": ["High", "Very High"]
}

# Ask user for risk appetite
risk = input("Enter risk appetite (Low / Moderate / High): ").strip().title()

# Validate input and recommend top 3 funds
if risk not in risk_map:
    print("Please enter Low, Moderate, or High.")
else:
    recommendations = (
        df[df["risk_grade"].isin(risk_map[risk])]
        .sort_values("sharpe_ratio", ascending=False)
        .head(3)
    )

    print("\nTop 3 Recommended Funds:")
    print(
        recommendations[
            ["scheme_name", "fund_house", "category", "risk_grade", "sharpe_ratio"]
        ].to_string(index=False)
    )