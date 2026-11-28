
import pandas as pd

from reports.data_quality_report import generate_report


def test_generate_report_creates_report_file(tmp_path, monkeypatch):
    clean_df = pd.DataFrame({
        "transaction_id": ["T001", "T002", "T003"]
    })

    rejected_df = pd.DataFrame({
        "transaction_id": ["T004"],
        "customer_id": ["C004"],
        "account_id": ["A004"],
        "transaction_timestamp": ["2026-01-01"],
        "amount": [-50]
    })

    clean_file = tmp_path / "clean_transactions.parquet"
    rejected_file = tmp_path / "rejected_transactions.csv"
    report_file = tmp_path / "data_quality_report.txt"

    clean_df.to_parquet(clean_file, index=False)
    rejected_df.to_csv(rejected_file, index=False)

    monkeypatch.setattr(
        "reports.data_quality_report.CLEAN_FILE", clean_file
    )
    monkeypatch.setattr(
        "reports.data_quality_report.REJECTED_FILE", rejected_file
    )
    monkeypatch.setattr(
        "reports.data_quality_report.REPORT_FILE", report_file
    )

    generate_report()

    assert report_file.exists()

    report = report_file.read_text()

    assert "Total Transactions: 4" in report
    assert "Valid Transactions: 3" in report
    assert "Rejected Transactions: 1" in report
    assert "Data Quality Rate: 75.00%" in report
    assert "Rejection Rate: 25.00%" in report
    assert "Invalid or Non-Positive Amounts: 1" in report
