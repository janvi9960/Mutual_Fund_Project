"""Clean core Bluestock mutual fund datasets.

The module cleans NAV history, investor transactions,
and scheme-performance data and saves the results to
the processed-data directory.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DIR = PROJECT_ROOT / "data" / "raw"
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"


def ensure_processed_directory() -> None:
    """Create the processed-data directory if it does not exist."""
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)


def clean_nav_history() -> pd.DataFrame:
    """Clean NAV history and save the processed dataset."""
    input_path = RAW_DIR / "02_nav_history.csv"
    output_path = PROCESSED_DIR / "02_nav_history_cleaned.csv"

    df = pd.read_csv(input_path)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df = df.sort_values(["amfi_code", "date"])

    df["nav"] = df.groupby("amfi_code")["nav"].ffill()

    df = df.drop_duplicates()
    df = df[df["nav"] > 0]
    df = df.dropna(subset=["date", "amfi_code", "nav"])

    df.to_csv(output_path, index=False)

    return df


def clean_investor_transactions() -> pd.DataFrame:
    """Clean investor transaction data and save the processed dataset."""
    input_path = RAW_DIR / "08_investor_transactions.csv"
    output_path = (
        PROCESSED_DIR / "08_investor_transactions_cleaned.csv"
    )

    df = pd.read_csv(input_path)

    df["transaction_type"] = (
        df["transaction_type"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df = df[df["amount_inr"] > 0]

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce",
    )

    df["kyc_status"] = (
        df["kyc_status"]
        .astype(str)
        .str.strip()
        .str.title()
    )

    df = df.dropna(
        subset=["transaction_date", "amount_inr"]
    )

    df.to_csv(output_path, index=False)

    return df


def clean_scheme_performance() -> pd.DataFrame:
    """Clean scheme-performance data and save the processed dataset."""
    input_path = RAW_DIR / "07_scheme_performance.csv"
    output_path = (
        PROCESSED_DIR / "07_scheme_performance_cleaned.csv"
    )

    df = pd.read_csv(input_path)

    df = df.drop_duplicates()

    for column in df.columns:
        if "return" in column.lower() or "expense" in column.lower():
            df[column] = pd.to_numeric(
                df[column],
                errors="coerce",
            )

    df = df[
        (df["expense_ratio_pct"] >= 0.1)
        & (df["expense_ratio_pct"] <= 2.5)
    ]

    df.to_csv(output_path, index=False)

    return df


def clean_all_datasets() -> None:
    """Clean all configured datasets used by the project."""
    ensure_processed_directory()

    clean_nav_history()
    clean_investor_transactions()
    clean_scheme_performance()


if __name__ == "__main__":
    clean_all_datasets()