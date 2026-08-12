"""Mutual fund recommendation engine.

Ranks funds within a selected investor risk appetite using
Sharpe ratio as the primary ranking metric.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent
PERFORMANCE_FILE = (
    PROJECT_ROOT
    / "data"
    / "processed"
    / "07_scheme_performance_cleaned.csv"
)

RISK_MAP = {
    "Low": ["Low"],
    "Moderate": ["Moderate", "Moderately High"],
    "High": ["High", "Very High"],
}


def load_performance_data() -> pd.DataFrame:
    """Load cleaned fund-performance data."""
    if not PERFORMANCE_FILE.exists():
        raise FileNotFoundError(
            f"Performance dataset not found: {PERFORMANCE_FILE}"
        )

    return pd.read_csv(PERFORMANCE_FILE)


def recommend_funds(
    risk: str,
    top_n: int = 3,
) -> pd.DataFrame:
    """Return the top funds for a selected risk appetite."""
    risk = risk.strip().title()

    if risk not in RISK_MAP:
        raise ValueError(
            "Risk appetite must be Low, Moderate, or High."
        )

    df = load_performance_data()

    recommendations = (
        df[df["risk_grade"].isin(RISK_MAP[risk])]
        .sort_values("sharpe_ratio", ascending=False)
        .head(top_n)
    )

    columns = [
        "scheme_name",
        "fund_house",
        "category",
        "risk_grade",
        "sharpe_ratio",
    ]

    return recommendations[columns]


def main() -> None:
    """Run the recommendation engine from the command line."""
    risk = input(
        "Enter risk appetite (Low / Moderate / High): "
    ).strip()

    recommendations = recommend_funds(risk)

    print("\nTop Recommended Funds:")
    print(recommendations.to_string(index=False))


if __name__ == "__main__":
    main()