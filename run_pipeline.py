"""Master execution script for the Bluestock Mutual Fund project.

Runs the core ETL pipeline:
1. Load and validate raw datasets.
2. Clean core datasets.
3. Load cleaned datasets into SQLite.
"""

from data_ingestion import validate_datasets
from data_cleaning import clean_all_datasets
from load_to_sqlite import load_to_sqlite


def run_pipeline() -> None:
    """Execute the complete ETL pipeline."""
    print("Starting Bluestock Mutual Fund ETL pipeline...")

    print("Validating raw datasets...")
    results = validate_datasets()

    missing_codes = results["missing_amfi_codes"]

    if missing_codes:
        raise ValueError(
            f"{len(missing_codes)} AMFI codes are missing "
            "from NAV history."
        )

    print("Raw dataset validation completed.")

    print("Cleaning datasets...")
    clean_all_datasets()
    print("Dataset cleaning completed.")

    print("Loading datasets into SQLite...")
    load_to_sqlite()
    print("SQLite loading completed.")

    print("ETL pipeline completed successfully.")


if __name__ == "__main__":
    run_pipeline()