import os
from pathlib import Path

# Main project folder
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Environment settings
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

# Data folders
RAW_DATA_FOLDER = PROJECT_ROOT / "data" / "raw"
PROCESSED_DATA_FOLDER = PROJECT_ROOT / "data" / "processed"

# Input and output files
INPUT_FILE = RAW_DATA_FOLDER / "financial_transactions.csv"
CLEAN_DATA_FILE = PROCESSED_DATA_FOLDER / "clean_transactions.parquet"
REJECTED_DATA_FILE = PROCESSED_DATA_FOLDER / "rejected_transactions.csv"

# Logging settings
LOG_FOLDER = PROJECT_ROOT / "logs"
LOG_FILE = LOG_FOLDER / "pipeline.log"