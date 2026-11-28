
import pandas as pd
import pytest

from src.transformation.clean_transactions import (
    validate_transactions,
    remove_duplicates,
    read_transactions,
)

def create_test_data():
    """Create sample transaction records for testing."""
    return pd.DataFrame({
        "transaction_id": ["T001", "T002", "T003"],
        "customer_id": ["C001", "C002", "C003"],
        "account_id": ["A001", "A002", "A003"],
        "amount": [100, 200, 300],
        "transaction_timestamp": [
            "2026-01-01",
            "2026-01-02",
            "2026-01-03"
        ]
    })


def test_missing_transaction_id_is_detected():
    df = create_test_data()
    df.loc[0, "transaction_id"] = None

    invalid = validate_transactions(df)

    assert invalid.tolist() == [True, False, False]


def test_invalid_amount_is_detected():
    df = create_test_data()
    df["amount"] = [100, 0, -50]

    invalid = validate_transactions(df)

    assert invalid.tolist() == [False, True, True]


def test_duplicate_transaction_id_is_detected():
    df = create_test_data()
    df.loc[2, "transaction_id"] = "T001"

    duplicates = remove_duplicates(df)

    assert duplicates.tolist() == [False, False, True]

def test_missing_input_file_is_detected(tmp_path):
    missing_file = tmp_path / "missing_file.csv"

    with pytest.raises(FileNotFoundError, match="Input file not found"):
        read_transactions(missing_file)

def test_empty_input_file_is_detected(tmp_path):
    empty_file = tmp_path / "empty_transactions.csv"
    empty_file.write_text("")

    with pytest.raises(pd.errors.EmptyDataError):
        read_transactions(empty_file)     

def test_missing_required_columns_are_detected(tmp_path):
    invalid_file = tmp_path / "invalid_transactions.csv"

    df = pd.DataFrame({
        "transaction_id": ["T001"],
        "amount": [100]
    })

    df.to_csv(invalid_file, index=False)

    with pytest.raises(ValueError, match="missing required columns"):
        read_transactions(invalid_file)           