
from pathlib import Path
import duckdb
import pandas as pd


def test_star_schema_tables_and_relationships(tmp_path):
    # Create sample transaction data
    transactions = pd.DataFrame({
        "transaction_id": ["T001", "T002", "T003"],
        "customer_id": ["C001", "C002", "C001"],
        "account_id": ["A001", "A002", "A001"],
        "transaction_timestamp": pd.to_datetime([
            "2026-01-01", "2026-01-02", "2026-01-01"
        ]),
        "amount": [100.0, 200.0, 300.0],
        "currency": ["USD", "USD", "USD"],
        "transaction_type": ["purchase", "purchase", "refund"],
        "merchant_category": ["Retail", "Food", "Retail"],
        "merchant_name": ["Store A", "Store B", "Store A"],
        "city": ["New York", "Boston", "New York"],
        "country": ["USA", "USA", "USA"],
        "payment_method": ["card", "card", "card"],
        "status": ["completed", "completed", "completed"],
        "fraud_flag": [0, 0, 0],
    })

    # Save sample data in a temporary folder
    data_folder = tmp_path / "data" / "processed"
    data_folder.mkdir(parents=True)

    parquet_file = data_folder / "clean_transactions.parquet"
    transactions.to_parquet(parquet_file, index=False)

    # Create a temporary SQL file using the real project SQL
    project_root = Path(__file__).resolve().parents[1]
    sql_text = (
        project_root / "sql" / "star_schema.sql"
    ).read_text()

    sql_text = sql_text.replace(
        "data/processed/clean_transactions.parquet",
        str(parquet_file)
    )

    # Create a temporary DuckDB database
    database_file = tmp_path / "test_warehouse.duckdb"
    connection = duckdb.connect(str(database_file))

    try:
        connection.execute(sql_text)

        # Check all five tables exist
        tables = {
            row[0]
            for row in connection.execute("SHOW TABLES").fetchall()
        }

        expected_tables = {
            "dim_customer",
            "dim_account",
            "dim_date",
            "dim_merchant",
            "fact_transactions",
        }

        assert expected_tables.issubset(tables)

        # Check fact table contains all three transactions
        transaction_count = connection.execute(
            "SELECT COUNT(*) FROM fact_transactions"
        ).fetchone()[0]

        assert transaction_count == 3

        # Check dimension surrogate keys are unique
        dimensions = {
            "dim_customer": "customer_key",
            "dim_account": "account_key",
            "dim_date": "date_key",
            "dim_merchant": "merchant_key",
        }

        for table, key in dimensions.items():
            total_keys, unique_keys = connection.execute(
                f"""
                SELECT COUNT(*), COUNT(DISTINCT {key})
                FROM {table}
                """
            ).fetchone()

            assert total_keys == unique_keys

        # Check fact table relationships
        foreign_keys = [
            "customer_key",
            "account_key",
            "date_key",
            "merchant_key",
        ]

        for key in foreign_keys:
            missing_keys = connection.execute(
                f"""
                SELECT COUNT(*)
                FROM fact_transactions
                WHERE {key} IS NULL
                """
            ).fetchone()[0]

            assert missing_keys == 0

    finally:
        connection.close()
