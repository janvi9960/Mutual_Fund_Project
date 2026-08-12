"""Load cleaned mutual fund datasets into the SQLite database."""

from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine


PROJECT_ROOT = Path(__file__).resolve().parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
DATABASE_PATH = PROJECT_ROOT / "bluestock_mf.db"


def load_to_sqlite() -> None:
    """Load cleaned datasets into SQLite fact tables."""
    engine = create_engine(f"sqlite:///{DATABASE_PATH}")

    nav_path = PROCESSED_DIR / "02_nav_history_cleaned.csv"
    transactions_path = (
        PROCESSED_DIR / "08_investor_transactions_cleaned.csv"
    )
    performance_path = (
        PROCESSED_DIR / "07_scheme_performance_cleaned.csv"
    )

    nav = pd.read_csv(nav_path)
    transactions = pd.read_csv(transactions_path)
    performance = pd.read_csv(performance_path)

    nav.to_sql(
        "fact_nav",
        engine,
        if_exists="replace",
        index=False,
    )

    transactions.to_sql(
        "fact_transactions",
        engine,
        if_exists="replace",
        index=False,
    )

    performance.to_sql(
        "fact_performance",
        engine,
        if_exists="replace",
        index=False,
    )


if __name__ == "__main__":
    load_to_sqlite()