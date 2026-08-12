"""Load and validate raw mutual fund datasets.

This module provides reusable functions for loading the project's
raw CSV files and validating AMFI scheme-code coverage.
"""

from pathlib import Path

import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parent
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"

DATA_FILES = [
    "01_fund_master.csv",
    "02_nav_history.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "07_scheme_performance.csv",
    "08_investor_transactions.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv",
]


def load_dataset(filename: str) -> pd.DataFrame:
    """Load one dataset from the raw-data directory."""
    file_path = RAW_DATA_DIR / filename

    if not file_path.exists():
        raise FileNotFoundError(f"Dataset not found: {file_path}")

    return pd.read_csv(file_path)


def load_all_datasets() -> dict[str, pd.DataFrame]:
    """Load all configured raw mutual fund datasets."""
    return {
        filename: load_dataset(filename)
        for filename in DATA_FILES
    }


def validate_amfi_codes(
    fund_master: pd.DataFrame,
    nav_history: pd.DataFrame,
) -> set[str]:
    """Return AMFI codes present in fund master but absent from NAV history."""
    fund_codes = set(fund_master["amfi_code"].astype(str))
    nav_codes = set(nav_history["amfi_code"].astype(str))

    return fund_codes - nav_codes


def validate_datasets() -> dict[str, object]:
    """Load core datasets and return basic validation results."""
    fund_master = load_dataset("01_fund_master.csv")
    nav_history = load_dataset("02_nav_history.csv")

    missing_codes = validate_amfi_codes(
        fund_master,
        nav_history,
    )

    return {
        "dataset_count": len(DATA_FILES),
        "fund_master_rows": len(fund_master),
        "nav_history_rows": len(nav_history),
        "missing_amfi_codes": missing_codes,
    }


if __name__ == "__main__":
    results = validate_datasets()

    if results["missing_amfi_codes"]:
        raise ValueError(
            "Some AMFI codes in fund_master are missing "
            "from nav_history."
        )